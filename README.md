# The Little Green Pod by.LaurenEmily website

Static site, plain HTML and CSS, no build step. Hosted on GitHub Pages (planned). Studio notes; excluded from the public site by `_config.yml`.

## Files

| Path | What it is |
| --- | --- |
| `index.html` and ten other pages | One file per page. Header and footer are repeated in each, so a menu change means editing every page. |
| `brand/tokens.css` | Every colour, size and space. Change values here, nowhere else. |
| `brand/components.css` | Shared components: buttons, header, hero, cards, form, footer. |
| `css/fonts.css` | Self-hosted Lancelot (large headings), Cabin (body, navigation, buttons), Belleza (for Optima, sub-headings) and Sacramento (for Handsome) in `/fonts`. |
| `css/site.css` | Page layouts. |
| `js/site.js` | Phone menu and contact form. The site works without it. |
| `images/photos/` | Lauren's photoshoot as WebP at 480, 800, 1200 and 1600px wide (plus 1280 to 2560px landscape crops of the pod for the home hero). Browsers load only the size they need. |
| `images/` | Also `og-image.jpg` (social card, from the shoot), `favicon.svg` and `brand/` (the footer illustration). |
| `client-docs/photos/` | The full-size originals from the shoot (41 photos, about 3 MB each) and the duplicate copies. Not published (`_config.yml`). |
| `brand/components.html` | The component reference page (not linked from the site, `noindex`). |

Stylesheets load in this order on every page: tokens, fonts, components, site.

## Content sources

- Treatments, prices, durations and descriptions: Lauren's Fresha listing, November 2026. Descriptions are copied word for word from Fresha (typos included); never reword them on the site. Each Book on Fresha button deep-links to that service (`?offerItemId=s:<id>`).
- **Updating prices:** when Lauren changes Fresha, run `python scripts/sync-fresha.py` (add `--check` to look without saving). It reads her public Fresha page and rewrites every price and duration tagged `data-fresha="s:<id>"`, plus the price range in the home page's structured data. New treatments on Fresha, ones that have gone, and names or descriptions she has reworded are listed for you to handle by hand, with a draft card for each new one. Then `git diff`, commit and push. Any new price you add to a page needs a `data-fresha` tag or the script won't see it. Fresha has no API, so this depends on how Fresha builds its page; if that changes, the script stops with an error and changes nothing.
- Reviews: copied word for word from Fresha. Update them by copying, never by rewording.
- Photos: Lauren's photoshoot (6000 by 4000px originals in `client-docs/photos/`). To add or change one, export it as WebP at 480, 800, 1200 and 1600px wide into `images/photos/` and update the `srcset`.

Search the HTML for `CONFIRM` (facts to check with Lauren) and `LAUNCH` (jobs before going live). Facts still missing also show on the preview as dashed `<mark class="tbc">CONFIRM: …</mark>` boxes, so Lauren can see them in place.

## Preview password

While the site is a preview, every page sits behind a password screen (`js/gate.js`). The password is remembered in the visitor's browser, so they enter it once.

- **Change the password:** run `node -e "console.log(require('crypto').createHash('sha256').update('NEW-PASSWORD').digest('hex'))"` and paste the result over `HASH` in `js/gate.js`. Everyone will need the new one.
- **What it does and doesn't do:** it keeps out visitors and search engines (with `noindex` on every page and `Disallow: /` in `robots.txt`). It is not real security: the files are still public, so anyone technical could read the page source. Don't put anything private on the site while it relies on this.

## Before launch

- Replace `YOUR_FORM_ID` in `contact.html` with a Formspree form that sends to Lauren's email.
- Set the domain: in `404.html` replace every `/by_laurenemily/` with `/` (its paths are absolute so it keeps its styles at any missed address), add canonical links, make `og:url` and `og:image` absolute, swap the preview address in the home page's structured data for the domain, add `sitemap.xml` and the Sitemap line in `robots.txt`.
- Confirm product brands, vegan and cruelty-free status, what to bring, and gift voucher details.
- Fill every `<mark class="tbc">` box: training and insurance, payment and cancellation terms, whether a Fresha account is needed, downtime, how consultations work for microneedling and peels, pregnancy positioning and timing, the practical questions about bringing a baby, voucher terms and an email address. None may remain at launch.
- Fresha listing name: if it changes from By.LaurenEmily, update the booking hand-off lines (search for `listed as By.LaurenEmily`).
- Swap the Instagram bio link from the old Sage Beauty Fresha page to this site or the By.LaurenEmily Fresha page.
- Get the illustrated logo as SVG (or PNG at 1000px+, transparent) and replace `images/brand/pod-door-illustration.webp` (cut from a 432px file, so soft on high-resolution screens). Also use it for the favicon and social card.
- Ask whether Lauren has, or wants, web licences for Optima and Handsome; until then Belleza and Sacramento stand in.
- Fresha still lists the business as By.LaurenEmily. Rename it there to match, if Lauren wants.
- Remove the preview gate: delete `js/gate.js`, the `<script src="js/gate.js">` and `noindex` lines marked LAUNCH in every page head, the "Preview gate" block in `brand/components.css`, and swap `robots.txt` to the commented launch rules.
- Run the launch-checklist skill.
