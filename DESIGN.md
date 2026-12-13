# DESIGN.md: The Little Green Pod by.LaurenEmily

Read before designing any page. The values live in `brand/tokens.css`; every component is in `brand/components.html` and `brand/components.css`. The usage guide is `brand/BRAND.md`, built from Lauren's brand guidelines (The Emilie Edit), which win over anything here.

## Direction

- **Name:** The Little Green Pod
- **Feel:** Calm and professional, quietly luxurious, with a natural and motherly warmth. "A place for wellness."
- **Colour:** Warm white ground, dark olive text, cream bands and cards, deep sage buttons. Sage green and grey sage as fills.
- **Type:** Lancelot (large headings, 32px and up) + Optima, or Belleza where Optima isn't installed (sub-headings) + Cabin (body, navigation, buttons, labels) + Sacramento standing in for Handsome (script flourishes).
- **Reference:** The illustrated pod door in the logo.

## Colour roles

| Role | Value | Use |
| --- | --- | --- |
| `--color-surface-page` | #FBF8F3 warm white | Page ground |
| `--color-surface-raised` | #EFE7DD cream (brand) | Cards, section bands |
| `--color-surface-field` | #FBF8F3 | Form fields |
| `--color-surface-fill` | #78947C sage (brand) | Fills only. Never small text on it or in it |
| `--color-surface-quiet` | #9DA28F grey sage (brand) | Decoration only |
| `--color-surface-photo` | #506453 | Behind photos while they load |
| `--color-surface-inverse` | #464A3D dark olive (brand) | Footer |
| `--color-text-primary` | #464A3D | Text |
| `--color-text-muted` | #6C6953 (deepened khaki) | Meta, hints |
| `--color-text-on-photo` | #FBF8F3 | Over photos, with `--color-photo-scrim` |
| `--color-text-on-inverse` / `-muted` | #FBF8F3 / #D3D5C9 | Footer text |
| `--color-accent` / `-hover` | #506453 deep sage / #464A3D olive | Book buttons, links, rating, script, one CTA band |
| `--color-accent-text` | #FBF8F3 | Text on the accent |
| `--color-border` | #E2D9CC | Decorative hairlines |
| `--color-border-strong` | #7C765C khaki (brand) | Form fields, tags (4.3:1) |
| `--color-focus` | #7C765C khaki | Focus ring |
| `--color-success` / `--color-error` | #3D6B45 / #A33A2B | Form feedback |

**60/30/10 split, by screen area:**

- **60% dominant:** `--color-surface-page`.
- **30% secondary:** `--color-surface-raised`, `--color-surface-fill`, `--color-surface-inverse`, `--color-border`, `--color-border-strong`, `--color-text-primary`, `--color-text-muted`.
- **10% accent:** `--color-accent`, `--color-accent-hover`. Book buttons, links, the 5.0 rating, at most one accent CTA band per page.
- Outside the split: photography, success, error, focus.

## Type

- Lancelot 400 for h1, h2, the hero, quotes, the rating and the wordmark name. The 5.0 rating sits in a deep sage seal (`.rating__score`): a 4.5rem filled circle in `--color-accent` with warm white figures and a fine ring 3px outside it, beside the muted label.
- Optima for h3, h4 and the "by.LaurenEmily" line of the logo, falling back to self-hosted Belleza (one weight, `font-synthesis-weight: none`).
- Cabin (self-hosted variable font, 400 to 700) for body text, buttons, labels and prices, because Belleza was hard to read at text sizes on phones. Buttons and labels at 600. FAQ questions at body size in 500, so the Lancelot group headings above them clearly lead. Navigation links are the exception: sentence case Optima (Belleza) with 0.02em tracking (`--tracking-nav`), 21px in the full menu and 22px in the phone menu, so the header feels as calm as the page. The phone menu lists the five main pages first, then the rest (Reviews, Questions, Gift vouchers, Contact) smaller in Cabin at 85% white under one line, with no rules between links and an outline Book on Fresha button. The five main links use the same short labels as the full menu (Treatments, For mums, About, The pod), and the last is Contact. Lancelot never goes below 32px except in the logo.
- Sacramento for script flourishes (`.script`): a few words, large, in the accent or white over photos. At most one per screen.
- Scale (rem): xs 0.875, sm 1, base 1.125, lg 1.3125, xl 1.625, 2xl 2, 3xl 2.625, 4xl 3.25, hero clamp(2.75rem, 7vw + 0.5rem, 4.75rem).
- Leading: 1.1 headings, 1.6 body. Measure 34rem (`--measure`), about 70 characters of Cabin. A `ch` measure overshoots in Cabin, whose 0 is wider than its letters.

## Space, shape, layout

- Space on a 4px grid: `--space-1` (4px) to `--space-24` (96px). Sections use `--space-12` on phones, `--space-16` from 48rem, `--space-24` from 64rem.
- Radius: 4px buttons and fields, 8px cards, 16px panels, `--radius-arch` (999px 999px 0 0) for arched photo frames only. Photos beside text are shaped with `--mask-pod-curve` (a mask, not a radius).
- One soft shadow, `--shadow-raised`, used sparingly. Cards are flat sage, not shadowed.
- Page max 90rem, gutter clamp(1.25rem, 5vw, 4rem): use the width, keep the air. Text stays at the 34rem measure; photos and layout fill the rest. Arch frames up to 32rem. Phone first. Layout steps up at 48rem; the header switches from the phone menu to the full menu at 68rem (about 1090px), because five links and the Book button need the room. Buttons use `--text-base` (18px). On phones the Menu button drops its visible word below about 430px.
- Site files: pages at the project root load brand/tokens.css, css/fonts.css (self-hosted Lancelot, Cabin, Belleza, Sacramento), brand/components.css, then css/site.css (page layouts).

## Component rules

- Every treatment card has its own **Book on Fresha** button linking to that service. One primary button per section.
- Treatments page from 64rem: each category (name and intro) sits in a left column and stays in view (sticky) while its cards scroll past on the right; the next category's section pushes it away and takes its place. Cards stack name above description between 64rem and 80rem, then go back to two columns. Phones and tablets: category above its cards.
- Home, Where to start (`.paths--book`): the three picks are laid out like treatment cards without the box, so a treatment looks the same everywhere: name, then price, time and tag on one line, the description, then Details and the Book button (Treatments for mums on the third) bottom right, close under the description with no line above them, so it is clear which pick they belong to. The list keeps its hairlines between picks and sits on the warm white band.
- Treatment cards stack one per row at full width. Any tag (Consultation needed, Your baby comes too) sits beside the price and time, dropping under them when it is too long for the line, so it never pushes the Book button onto a new line. From 48rem: name, price and tag on the left, description and note on the right, then a footer row under a hairline with Book on Fresha bottom right. On a cream band the cards sit on the warm white ground. On the treatments page each card shows its most descriptive paragraph and any note (consultation, patch test, price range) and folds the rest into a native `<details>` (`.treatment__more`, "More about this treatment"); the Mums page shows both cards in full. Microneedling and the peel say how the consultation happens, and the lash lift and Signature Brows link straight to the patch-test booking. Each category ends with "Back to treatment types" (`.back-link`) below 64rem.
- Every link to Fresha (booking, gift vouchers, reviews) opens in a new tab, with a visually hidden "(opens in a new tab)" for screen readers. Every button that opens a new tab ends in a small arrow up and to the right (`--icon-external`, drawn as a mask in the text colour).
- Booking hand-off: a quiet line wherever someone is about to leave for Fresha says that Fresha opens and that the listing is called By.LaurenEmily, and links to Paying and cancelling in the FAQ (`faq.html#paying`). It sits inside the hero booking card (`.hero-card__note`), under the treatments intro (`.handoff-note`, with the payment and cancellation terms) and in the help card.
- Header (every page): a floating rounded bar (`--radius-lg`), inset from the screen edges by `--gutter-edge` (8px on phones), sticky 12px from the top. At the top of a page it is see-through with olive type (white type and an outline Book button over the home photo). Once the page scrolls, js/site.js adds `.is-scrolled` and it fills with deep sage (`--color-accent`) with warm white type and a light Book button. Opening the phone menu, or no JavaScript, shows the deep sage state. While the phone menu is open, an olive dim (50%) covers the page behind it. The home hero fills the screen (`100svh`) under it.
- Home hero entrance (CSS only, `--ease-lux`): the photo settles from a 1.08 zoom over 2.8s, the headline rises word by word from behind its baseline (95ms apart), then the lead and booking card fade and drift up, finishing by about 2.7s. Reduced motion: no animation.
- Photos beside text slide in from their screen edge as you scroll down (js/site.js). They start 40% of the way out, never fully hidden, move only forwards and stay put when you scroll back up. No JavaScript or reduced motion: they sit in place.
- Hero: the pod photo full-bleed under an even sage wash (`--color-photo-dim`) that tones down the pale brick, deeper at the top behind the navbar and at the bottom behind the words (`--color-photo-scrim`). On phones that lower shade reaches further up, because the stacked words sit over the brick. Big white Lancelot headline bottom left, on two lines where the screen is wide enough, with the lead under it in Optima (Belleza). Bottom right, a dark olive booking card (`--color-surface-glass`, 92%, no blur) for Begin your skin journey with a small photo of Lauren and a What to expect link, and a light full-width Book on Fresha button attached below. A hairline across the card's foot carries the booking hand-off line. The top shade holds at full strength for the first 3rem before fading, so the white header type clears 4.5:1. On phones the card sits under the words.
- Page-top card (About, Mums, Gift vouchers, Treatments): the opening section is `.page-header--card`, a cream card exactly as wide as the header, with the text on the left and a photo filling the right half edge to edge (pod curve), at least 72vh tall from 48rem. Treatments uses the treatment bed photo. The section below it alternates colour so the card never sits on cream.
- Every photo beside text uses `.half`: the section splits in two and the photo fills one half right to the screen edge, shaped by the pod's curved edge (`--mask-pod-curve`, mirrored on the left): the stretch you see in the home hero photo at its true proportions, rising from the bottom corner on the text side and leaning gently in. At the top it takes in about a third of the photo's height; it never stretches across the photo. Never taller than the view. Alternate sides down a page. On the home page, the Mums gift section and the About text section, photo sections use `.half--card` instead: a warm white card inside the page width on a cream band, photo filling one half of the card edge to edge, text the other. The home bands alternate cream (photo cards) and warm white (Where to start, reviews). There is no olive sprig ornament: it was removed on 3 December 2026.
- Header: "The Little Green Pod" alone, in Lancelot (`.wordmark`). The full lockup, with "by.LaurenEmily" in Optima centred beneath (italic L), is used in the footer and on the password screen.
- Treatments page: "Not sure which to choose?" is a full-width dark sage card (`.help-card`, `--color-accent` ground) with Book Begin your skin journey and Send me a message, placed first, straight after the page-top card, so undecided visitors meet it before the list. It is the only accent card on the site.
- Footer (every page), dark olive: a sign-off line ("Your little space to slow down", no full stop) with Book on Fresha, three columns (Finding me, Opening hours, More), then the logo, in the proportions of Lauren's logo artwork and sized from the illustration's width (`--mark`). From 48rem: the pod door illustration (`images/brand/pod-door-illustration.webp`, 30cqi up to 24rem) on the left, "The Little Green Pod" in Lancelot (1.35 times the illustration's width) with "by.LaurenEmily" in Optima centred beneath, centred on the page with clear space of 9cqi above and below. On phones it stacks, the name about as wide as the illustration. The floating header slides away while the footer logo is on screen (`.is-away`), as on the Michelle Handley site, so two logos never share a screen.
- Home hero photo: the pod in the garden (`pod-garden`), a 16:10 crop on wide screens and the full portrait photo on phones.
- The pod page: a bento grid of eight rounded tiles (`.bento`), four columns from 64rem with two large and two tall tiles, two columns below. Each caption sits on the photo in a small paper chip.
- Reviews: one at a time, as a big statement quote (`.statement`) in a break between sections, after the Tengile MalaMala site. Lancelot in deep sage, about 54px on desktop and 30px on phones (smaller for reviews over 220 characters, `.statement--long`), left-aligned and set in from the page edge (long reviews capped at 48ch so they stay readable), with the opening quote mark hanging outside the text. A small attribution beneath: name in Lancelot, then treatment and date. No card. Home (Carrie, who answers the worries about sensitive skin and aftercare, with a link to the Reviews page; the 5.0 sits with Where to start), About (Lydia), The pod (Evie), Treatments between the relaxing and advanced groups (Georgina), Mums (Jo, Skin to Skin Facial, then Philippa, The Mama Glow, parted by a hairline, after the pregnancy and baby details), and on the Reviews page all eight one after another, parted by hairlines. No star ratings: Fresha only gives the overall 5.0.
- Contact page: the intro and Book on Fresha on the left, the message form in a cream card on the right (`.contact-top`, `.contact-card`), so visitors can choose either. Phones: the card follows the intro. Its footer drops the Finding me and Opening hours columns, because the page shows both in full just above.
- Mums page: the page-top links to the two treatments are text links, so the only filled buttons are Book. "During pregnancy and breastfeeding" and "Bringing your baby" answer the practical questions as label and answer pairs (`.facts`, a `<dl>`). Two mums' reviews (Jo for the Skin to Skin Facial, Philippa for the Mama Glow) sit between those details and the gift card.
- The pod page: the Visiting facts run in a row across the band from 48rem (`.ticks--row`).
- Gift vouchers page: the footer's call to action is Buy a gift voucher instead of Book on Fresha.
- Reviews are copied word for word from Fresha, with first name and month. Never invented or reworded. Emojis are left out.
- Location shows the street and town (Archford Gardens, Stafford, England). The full address is sent after booking.
- Hardening: visible focus ring, real labels, 44px targets, `prefers-reduced-motion`, `dvh` not `100vh`, no raw hex outside `tokens.css`. The focus ring is khaki on light grounds and warm white on the header, footer, CTA bands, the help card and the hero booking card. The skip link keeps its warm white text on hover.
- Facts still to confirm with Lauren show on the preview as `<mark class="tbc">CONFIRM: …</mark>` (a dashed outline in the text colour), each with a matching `<!-- CONFIRM -->` comment. None may remain at launch.
