# By.LaurenEmily website

Static site, plain HTML and CSS, no build step. Hosted on GitHub Pages (planned). Studio notes; excluded from the public site by `_config.yml`.

## Files

| Path | What it is |
| --- | --- |
| `index.html` and nine other pages | One file per page. Header and footer are repeated in each, so a menu change means editing every page. |
| `brand/tokens.css` | Every colour, size and space. Change values here, nowhere else. |
| `brand/components.css` | Shared components: buttons, header, hero, cards, form, footer. |
| `css/fonts.css` | Self-hosted Gilda Display and Figtree (`/fonts`). |
| `css/site.css` | Page layouts. |
| `js/site.js` | Phone menu and contact form. The site works without it. |
| `images/` | Lauren's photos as WebP at 720 and 1280px wide, plus `og-image.jpg` and `favicon.svg`. |
| `brand/components.html` | The component reference page (not linked from the site, `noindex`). |

Stylesheets load in this order on every page: tokens, fonts, components, site.

## Content sources

- Treatments, prices, durations and descriptions: Lauren's Fresha listing, November 2026. Each Book on Fresha button deep-links to that service (`?offerItemId=s:<id>`).
- Reviews: copied word for word from Fresha. Update them by copying, never by rewording.
- Photos: Lauren's Fresha venue photos (1280px). Swap for full-resolution originals when she sends them.

Search the HTML for `CONFIRM` (facts to check with Lauren) and `LAUNCH` (jobs before going live).

## Before launch

- Replace `YOUR_FORM_ID` in `contact.html` with a Formspree form that sends to Lauren's email.
- Set the domain: add canonical links, make `og:url` and `og:image` absolute, add `sitemap.xml` and the Sitemap line in `robots.txt`.
- Confirm opening hours, product brands, vegan and cruelty-free status, what to bring, and gift voucher details.
- Swap the Instagram bio link from the old Sage Beauty Fresha page to this site or the By.LaurenEmily Fresha page.
- Run the launch-checklist skill.
