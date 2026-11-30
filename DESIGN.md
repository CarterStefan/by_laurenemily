# DESIGN.md: By.LaurenEmily

Read before designing any page. The values live in `brand/tokens.css`; every component is in `brand/components.html` and `brand/components.css`. The usage guide is `brand/BRAND.md`.

## Direction

- **Name:** Celadon Sage
- **Feel:** Calm and quietly expert, like a Korean skincare counter, with the warmth of Lauren's garden pod.
- **Colour:** Porcelain ground, deep pine text, deep sage accent. Soft sage for cards and fills.
- **Type:** Gilda Display (headings) + Figtree (text).
- **Reference:** Grey-green celadon glaze, the colour of dried sage leaves, on cream porcelain.

## Colour roles

| Role | Value | Use |
| --- | --- | --- |
| `--color-surface-page` | #F6F5EF porcelain | Page ground |
| `--color-surface-raised` | #E6EADD pale sage | Cards, section bands |
| `--color-surface-field` | #FBFAF6 | Form fields |
| `--color-surface-fill` | #AEBB9C sage leaf | Tags, ornaments. Never a text colour |
| `--color-surface-photo` | #5A6E57 | Photo placeholder |
| `--color-surface-inverse` | #1F302C deep pine | Footer |
| `--color-text-primary` | #1F302C | Text |
| `--color-text-muted` | #5A6457 | Meta, hints |
| `--color-text-on-photo` | #FBFAF6 | Over photos, with `--color-photo-scrim` |
| `--color-text-on-inverse` / `-muted` | #F6F5EF / #C5D0BF | Footer text |
| `--color-accent` / `-hover` | #52684F / #435641 | Book buttons, links, rating, one CTA band |
| `--color-accent-text` | #F6F5EF | Text on the accent |
| `--color-border` | #D4DAC8 | Decorative hairlines |
| `--color-border-strong` | #7A8775 | Form fields (3.5:1) |
| `--color-focus` | #2F6B63 celadon teal | Focus ring only |
| `--color-success` / `--color-error` | #3D6B45 / #A33A2B | Form feedback |

**60/30/10 split, by screen area:**

- **60% dominant:** `--color-surface-page`.
- **30% secondary:** `--color-surface-raised`, `--color-surface-fill`, `--color-surface-inverse`, `--color-border`, `--color-border-strong`, `--color-text-primary`, `--color-text-muted`.
- **10% accent:** `--color-accent`, `--color-accent-hover`. Book buttons, links, the 5.0 rating, at most one accent CTA band per page.
- Outside the split: photography, success, error, focus.

## Type

- Gilda Display 400 for h1 to h4, the hero, quotes and the wordmark. One weight only, never bold.
- Figtree 400 for text, 600 for labels, buttons and prices.
- Scale (rem): xs 0.8125, sm 0.9375, base 1.0625, lg 1.25, xl 1.5, 2xl 1.875, 3xl 2.375, 4xl 3, hero clamp(2.5rem, 7vw + 0.5rem, 4.25rem).
- Leading: 1.15 headings, 1.6 body. Measure 65ch.

## Space, shape, layout

- Space on a 4px grid: `--space-1` (4px) to `--space-24` (96px). Sections use `--space-12` on phones, `--space-16` from 48rem, `--space-24` from 64rem.
- Radius: 4px buttons and fields, 8px cards, 16px panels, `--radius-arch` (999px 999px 0 0) for arched photo frames only. Photos beside text are shaped with `--mask-pod-curve` (a mask, not a radius).
- One soft shadow, `--shadow-raised`, used sparingly. Cards are flat sage, not shadowed.
- Page max 90rem, gutter clamp(1.25rem, 5vw, 4rem): use the width, keep the air. Text stays at 65ch; photos and layout fill the rest. Arch frames up to 32rem. Phone first. Layout steps up at 48rem; the header switches from the phone menu to the full menu at 64rem, because six links and the Book button need the room.
- Site files: pages at the project root load brand/tokens.css, css/fonts.css (self-hosted fonts), brand/components.css, then css/site.css (page layouts).

## Component rules

- Every treatment card has its own **Book on Fresha** button linking to that service. One primary button per section.
- Treatment cards stack one per row at full width. From 48rem: name and price on the left, description and note on the right, then a footer row under a hairline with the tag bottom left and Book on Fresha bottom right (right even when there is no tag). On a sage band the cards sit on porcelain.
- Every link to Fresha (booking, gift vouchers, reviews) opens in a new tab, with a visually hidden "(opens in a new tab)" for screen readers.
- Home hero is about two thirds of the screen high (`clamp(32rem, 72dvh, 50rem)`), so the next section peeks above the fold.
- Photos beside text slide in from their screen edge as you scroll down (js/site.js). They start 40% of the way out, never fully hidden, move only forwards and stay put when you scroll back up. No JavaScript or reduced motion: they sit in place.
- Hero: her photo full-bleed, dark scrim from the bottom, white Gilda headline on the calm part of the image, Book on Fresha plus one light ghost button.
- Every photo beside text uses `.half`: the section splits in two and the photo fills one half right to the screen edge, shaped by the pod's curved edge (`--mask-pod-curve`, mirrored on the left): the stretch you see in the home hero photo at its true proportions, rising from the bottom corner on the text side and leaning gently in. At the top it takes in about a third of the photo's height; it never stretches across the photo. Never taller than the view. Alternate sides down a page. Long text uses `.half--sticky` so the photo stays in view. On the home page the photo sections use `.half--card` instead: a porcelain card inside the page width on a sage band, photo filling one half of the card edge to edge, text the other. The home bands alternate sage (photo cards) and porcelain (Where to start, reviews). The olive sprig appears at most once per screen.
- Treatments page: "Not sure which to choose?" is a full-width dark sage card (`.help-card`, `--color-accent` ground) with Book Begin your skin journey and Send me a message. It is the only accent card on the site.
- Reviews are copied word for word from Fresha, with first name and month. Never invented or edited.
- Location shows area and postcode district only (Stafford, ST18, Milwich area). The full address is sent after booking.
- Hardening: visible focus ring, real labels, 44px targets, `prefers-reduced-motion`, `dvh` not `100vh`, no raw hex outside `tokens.css`.
