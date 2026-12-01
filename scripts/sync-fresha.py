#!/usr/bin/env python3
"""Bring the site's treatment prices and durations into line with Lauren's Fresha page.

Run from the project folder:

    python scripts/sync-fresha.py           update the HTML and report what changed
    python scripts/sync-fresha.py --check   only report; change nothing

How it works
------------
Fresha has no public API, but Lauren's public Fresha page carries her full
service list as data inside the page. This script reads that page once and:

1. Updates every price on the site that is tagged with a Fresha service id,
   for example <p class="card__meta" data-fresha="s:25351097">. It rewrites the
   price and the duration only; the words around them are left alone. A tag can
   list several ids ("s:1 s:2"): it then shows the lowest price, as "From £X"
   when they differ.
2. Updates the price range in the home page's structured data (for Google).
3. Lists treatments that are on Fresha but not on the site, with a draft card
   to paste into treatments.html, and treatments on the site that have gone
   from Fresha. It never adds or removes a treatment by itself: the site's
   wording is written by hand, so a person decides.
4. Compares names and descriptions with the last run (fresha-snapshot.json)
   and lists any Lauren has changed, so the site's wording can be checked.

If Fresha changes how its page is built, the script stops with an error and
changes nothing. Standard library only; needs Python 3.9 or later.
"""

import argparse
import html
import json
import re
import sys
import urllib.request
from pathlib import Path

FRESHA_URL = "https://www.fresha.com/a/by-laurenemily-stafford-archford-gardens-ejxsmpq6"
BOOKING_URL = FRESHA_URL + "/booking"
ROOT = Path(__file__).resolve().parent.parent
SNAPSHOT = Path(__file__).resolve().parent / "fresha-snapshot.json"

# Fresha category name -> the section of treatments.html it belongs in
SECTIONS = {
    "start your skin journey here": "#start (Start your skin journey)",
    "just want to relax - click here": "#relax (Just want to relax)",
    "advanced skin treatments": "#advanced (Advanced skin treatments)",
    "for mums & mums to be": "#mums (For mums and mums-to-be), and consider mums.html",
    "lashes & brows": "#lashes-brows (Lashes and brows)",
}

TAG = re.compile(r'<(p|span)\b([^>]*?)\sdata-fresha="([^"]+)"([^>]*)>(.*?)</\1>', re.S)


def fail(message):
    print(f"\nStopped: {message}\nNothing on the site was changed.", file=sys.stderr)
    sys.exit(2)


# ---------- Reading Fresha ----------

def fetch_services():
    request = urllib.request.Request(FRESHA_URL, headers={
        "User-Agent": "Mozilla/5.0 (compatible; site price sync)",
        "Accept-Language": "en-GB",
    })
    try:
        with urllib.request.urlopen(request, timeout=30) as response:
            page = response.read().decode("utf-8")
    except Exception as error:  # network, HTTP error, timeout
        fail(f"could not load the Fresha page ({error}).")

    match = re.search(r'<script id="__NEXT_DATA__"[^>]*>(.*?)</script>', page, re.S)
    if not match:
        fail("the Fresha page no longer has its service data where this script expects it. "
             "Fresha may have changed its site; the script needs updating.")
    try:
        groups = json.loads(match.group(1))["props"]["pageProps"]["data"]["location"]["services"]
    except (KeyError, TypeError, ValueError):
        fail("the Fresha service data has a new shape. The script needs updating.")

    services = {}
    for group in groups:
        category = group.get("name", "").strip()
        for item in group.get("items", []):
            sid = item["id"]
            if sid in services and services[sid]["category"] != "Featured":
                continue  # Featured repeats services from the real categories
            services[sid] = {
                "name": item["name"].strip(),
                "category": category,
                "price_type": item.get("priceType", "FIXED"),
                "price": (item.get("retailPrice") or {}).get("value"),
                "variants": len(item.get("variants") or []),
                "min_seconds": item.get("minInSeconds"),
                "max_seconds": item.get("maxInSeconds"),
                "description": (item.get("description") or "").strip(),
            }
    if not services:
        fail("Fresha returned no services.")
    return services


# ---------- Formatting, in the site's own style ----------

def money(value):
    return f"£{value:,.0f}" if float(value).is_integer() else f"£{value:,.2f}"


def price_text(service):
    kind, value = service["price_type"], service["price"]
    if kind == "FREE" or value == 0:
        return "Free"
    if value is None:
        return None
    if kind == "FIXED" and service["variants"] <= 1:
        return money(value)
    return f"From {money(value)}"  # STARTS_AT, a price that varies, or several options


def one_duration(seconds):
    hours, minutes = divmod(round(seconds / 60), 60)
    parts = ([f"{hours} hr"] if hours else []) + ([f"{minutes} min"] if minutes else [])
    return " ".join(parts) or "0 min"


def duration_text(service):
    low, high = service["min_seconds"], service["max_seconds"]
    if not low:
        return None
    if high and high != low:
        return f"{one_duration(low)} to {one_duration(high)}"
    return one_duration(low)


def combined(ids, services):
    """Price and duration for a tag. Several ids show the lowest price."""
    chosen = [services[i] for i in ids]
    prices = [s for s in chosen if price_text(s) is not None]
    cheapest = min(prices, key=lambda s: s["price"] or 0)
    price = price_text(cheapest)
    if len({s["price"] for s in prices}) > 1 and not price.startswith(("From", "Free")):
        price = f"From {price}"
    return price, duration_text(chosen[0])


# ---------- Updating the HTML ----------

def update_tags(text, services, changes, missing, used, page):
    def replace(match):
        tag, before, id_list, after, inner = match.groups()
        ids = id_list.split()
        used.update(ids)
        gone = [i for i in ids if i not in services]
        if gone:
            missing.extend((page, i, re.sub(r"<[^>]+>", "", inner).strip()) for i in gone)
            return match.group(0)
        price, duration = combined(ids, services)

        if '<strong class="price">' in inner:
            new_inner = re.sub(r'(<strong class="price">)[^<]*(</strong>)',
                               lambda m: m.group(1) + price + m.group(2), inner, count=1)
            if duration:
                new_inner = re.sub(r'(</strong>\s*<span>)[^<]*(</span>)',
                                   lambda m: m.group(1) + duration + m.group(2), new_inner, count=1)
        else:  # inline, inside a sentence: "From £60, 1 hr"
            new_inner = f"{price}, {duration}" if duration else price

        if new_inner != inner:
            old_plain = re.sub(r"<[^>]+>", " ", inner).split()
            new_plain = re.sub(r"<[^>]+>", " ", new_inner).split()
            changes.append((page, services[ids[0]]["name"], " ".join(old_plain), " ".join(new_plain)))
        return f'<{tag}{before} data-fresha="{id_list}"{after}>{new_inner}</{tag}>'

    return TAG.sub(replace, text)


def update_price_range(text, services, changes, page):
    paid = [s["price"] for s in services.values() if s["price"]]
    if not paid:
        return text
    new = f'"priceRange": "{money(min(paid))} to {money(max(paid))}"'

    def replace(match):
        if match.group(0) != new:
            changes.append((page, "Price range for Google", match.group(1), new.split('"')[3]))
        return new

    return re.sub(r'"priceRange": "([^"]*)"', replace, text)


# ---------- Reporting ----------

def slug(name):
    name = re.sub(r"\s*\(.*?\)|\s+-\s+(new|returning) clients", "", name, flags=re.I)
    return re.sub(r"[^a-z0-9]+", "-", name.lower()).strip("-")


def draft_card(sid, service):
    name = html.escape(service["name"])
    paragraphs = [p.strip() for p in service["description"].split("\n\n") if p.strip()]
    body = "\n".join(f"            <p>{html.escape(' '.join(p.split()), quote=False)}</p>" for p in paragraphs) \
        or "            <p>WRITE A DESCRIPTION</p>"
    duration = duration_text(service) or ""
    return f'''        <article class="card treatment" id="{slug(service["name"])}">
          <div class="treatment__head">
            <h3 class="card__title">{name}</h3>
            <p class="card__meta" data-fresha="{sid}"><strong class="price">{price_text(service)}</strong><span>{duration}</span></p>
          </div>
          <div class="card__body">
{body}
          </div>
          <div class="card__actions">
            <a class="btn" href="{BOOKING_URL}?offerItemId={sid}" target="_blank" rel="noopener">Book on Fresha<span class="visually-hidden">: {name}</span><span class="visually-hidden"> (opens in a new tab)</span></a>
          </div>
        </article>'''


def copy_changes(services):
    """Names and descriptions Lauren has edited on Fresha since the last run."""
    if not SNAPSHOT.exists():
        return []
    try:
        previous = json.loads(SNAPSHOT.read_text(encoding="utf-8"))
    except ValueError:
        return []
    found = []
    for sid, now in services.items():
        before = previous.get(sid)
        if not before:
            continue
        for field, label in (("name", "name"), ("description", "description")):
            if before.get(field) != now[field]:
                found.append((sid, now["name"], label, before.get(field, ""), now[field]))
    return found


def main():
    parser = argparse.ArgumentParser(description="Sync treatment prices from Fresha.")
    parser.add_argument("--check", action="store_true", help="report only; change no files")
    args = parser.parse_args()
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")

    print(f"Reading {FRESHA_URL}")
    services = fetch_services()
    print(f"Found {len(services)} treatments on Fresha.\n")

    changes, missing, used, edited = [], [], set(), {}
    for path in sorted(ROOT.glob("*.html")):
        original = path.read_bytes().decode("utf-8")  # bytes keep the line endings as they are
        text = update_tags(original, services, changes, missing, used, path.name)
        for sid in sorted(set(re.findall(r"offerItemId=(s:\d+)", original))):
            if sid not in services:
                missing.append((path.name, sid, "a Book on Fresha link"))
        text = update_price_range(text, services, changes, path.name)
        if text != original:
            edited[path] = text

    # 1. Prices and durations
    if changes:
        print("PRICES AND DURATIONS" + (" (not saved: --check)" if args.check else " UPDATED"))
        for page, name, old, new in changes:
            print(f"  {page}: {name}\n      {old}  ->  {new}")
    else:
        print("Prices and durations: all match Fresha.")

    # 2. New on Fresha
    new_ids = [sid for sid in services if sid not in used]
    if new_ids:
        print("\nON FRESHA BUT NOT ON THE SITE: add these by hand")
        for sid in new_ids:
            s = services[sid]
            where = SECTIONS.get(s["category"].lower(), f'a section for "{s["category"]}"')
            print(f"\n  {s['name']}  ({price_text(s)}, {duration_text(s)})")
            print(f"  Fresha category: {s['category']}  ->  treatments.html {where}")
            print("  Draft card (edit the wording to match the site's voice):\n")
            print(draft_card(sid, s))

    # 3. Gone from Fresha
    if missing:
        print("\nON THE SITE BUT NO LONGER ON FRESHA: remove or update by hand")
        for page, sid, shown in sorted(set(missing)):
            print(f"  {page}: {sid} ({shown})")

    # 4. Wording changed on Fresha
    edits = copy_changes(services)
    if edits:
        print("\nWORDING CHANGED ON FRESHA SINCE THE LAST RUN: check the site's copy still fits")
        for sid, name, label, before, after in edits:
            print(f"\n  {name} ({sid}): {label}")
            print(f"    was: {' '.join(before.split())}")
            print(f"    now: {' '.join(after.split())}")

    if not args.check:
        for path, text in edited.items():
            path.write_bytes(text.encode("utf-8"))
        SNAPSHOT.write_text(json.dumps(services, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    print()
    if args.check:
        print("Checked only. Run without --check to save the price changes.")
    elif edited:
        print("Saved. Review with: git diff")
        print('Then publish with: git commit -am "Update prices from Fresha" && git push')
    else:
        print("Nothing to save.")


if __name__ == "__main__":
    main()
