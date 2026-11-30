# The Little Green Pod by.LaurenEmily: brand guide for the website

v2.0, November 2026. Built from Lauren's brand guidelines by The Emilie Edit (colours, fonts, logo, mood board and feed). This file covers how those guidelines work on the website. The values live in `tokens.css`; every component is shown in `components.html`.

## Direction

- **Name:** The Little Green Pod
- **Feel:** Calm and professional, with a quietly luxurious finish and a natural, motherly warmth. "A place for wellness."
- **Colour:** Warm white ground, dark olive text, sage green and cream from the pod itself, deep sage for buttons.
- **Type:** Lancelot for large headings, Optima for sub-headings and the written word, Handsome for the odd script flourish.
- **Reference:** The illustrated pod door in the logo: sage arch, cream door, wreath, potted olive trees.

## Voice

Lauren speaks for herself, in the first person. The guidelines ask for a calm, natural and motherly tone, with the personality of a therapist you already know and the polish of a calm, professional salon.

| Do | Example |
| --- | --- |
| Speak as Lauren, to one person | "I'll talk you through what your skin needs before we start." |
| Invite gently, like a friend who looks after you | "Take a moment to pause, breathe, and reconnect with yourself." |
| Answer the worry before it is asked | "Not sure what to book? Start with Begin your skin journey and I'll choose on the day." |

| Do not | Instead of |
| --- | --- |
| Use salon or clinic jargon | "Advanced dermal resurfacing protocol" |
| Push or rush | "Book now before it's too late!" |
| Promise results you can't stand behind | "Guaranteed flawless skin in one session" |

Words to lean on: wellness, pause, rest, slow down, cosy, glow, your skin, the pod. The finish can feel luxurious, but the copy does not say "luxury". Also avoid: stress, treat yourself, flawless, anti-ageing promises.

## Colour

The five brand colours, and how each works on screen:

| Brand colour | Hex | On the website |
| --- | --- | --- |
| Sage green | #78947C | Fills, the favicon, behind photos as they load. Too light for small text (3.1:1). |
| Dark olive | #464A3D | Text, the footer, the hero booking card. |
| Khaki | #7C765C | Form field borders and the focus ring. Deepened to #6C6953 for muted text. |
| Warm cream | #EFE7DD | Cards and section bands. |
| Grey sage | #9DA28F | Decoration only. |

Two shades are worked out from the brand colours so text passes contrast: **deep sage #506453** for Book buttons and links (6.0:1 on the page), and **warm white #FBF8F3**, the guidelines' page colour, for the page ground.

Split by how much of each screen it covers: 60% warm white page, 30% cream bands and cards with olive text, 10% deep sage (Book buttons, links, the rating, one band per page).

**Text may use:** olive on warm white or cream (7.4 to 8.6:1); deep sage on warm white or cream (5.2 to 6.0:1); muted khaki on warm white or cream (4.5 to 5.2:1); warm white on deep sage or olive (6.0 to 8.6:1); warm white on photos, always with the olive scrim.

**Never text:** sage green and grey sage, except headings of 24px and up.

All 30 pairings in `pairs.txt` pass WCAG AA.

## Type

| Role | Guidelines | On the website | Size (phone / wide) |
| --- | --- | --- | --- |
| Logo name and large headings (h1, h2, hero, quotes) | Lancelot | Lancelot | h1 42 / 52px, h2 32 / 42px |
| Sub-heading (h3, h4) | Optima | Optima, or Belleza | 26 / 32px |
| Written word (body, buttons, labels) | Optima | Optima, or Belleza | body 18px, line height 1.6 |
| Script flourish | Handsome | Sacramento | 32 to 44px |

**Licences.** Lancelot is free (SIL Open Font License) and self-hosted. Optima and Handsome are paid fonts, and their web licences are separate from the desktop or Canva licence used for social posts. Until Lauren buys web licences:

- Text uses Optima where the visitor's device already has it (Apple devices), and **Belleza** everywhere else, a free font drawn on the same lines.
- Script uses **Sacramento**, a free monoline script close to Handsome.

If Lauren has, or buys, web licences, add the files to `/fonts` and the `@font-face` rules to `css/fonts.css`; nothing else changes.

Belleza has one weight, so nothing on the site is bold: emphasis comes from size, colour and Lancelot. Script is for a few words at a time ("a place for wellness", "Treatment list…"), never sentences, and always large.

## Logo

The guidelines give two versions: the illustrated pod door above the name, and the name on its own. The website header uses the name on its own, set as live text so it stays sharp at every size:

- "The Little Green Pod" in Lancelot, with "by.LaurenEmily" in Optima (Belleza where Optima isn't installed), smaller and centred beneath, the L in italic.
- The header shows "The Little Green Pod" on its own; the footer and password screen show both lines.
- Dark olive on light grounds, warm white over photos and on the footer.

The footer shows the full logo at the width of the page: the illustration, then the name and by-line as live text. The illustration is cut out of the 432px logo file Lauren supplied (`images/brand/pod-door-illustration.webp`, 341 by 355px), so it is shown no wider than 24rem.

**Still needed from Lauren:** the illustrated logo as SVG, or PNG at 1000px or more with a transparent background, so the footer illustration is sharp on high-resolution screens and can also be used for the social card and favicon. The current favicon is a simple drawing of the pod door in the brand colours.

## Signature details

- **The arch:** from the pod door, as on the logo and the guidelines' colour swatches. Photos beside text run to the edge of the screen with the pod's curved edge on the text side. Gallery photos on The pod page stay plain rectangles.
- **The olive sprig:** a small line drawing above headings that open a new topic, like the sprigs on the mood board. One per screen at most.
- **Line-drawn flowers:** the guidelines' daisies and sunflowers are not on the site yet. They need Lauren's or Emilie's original artwork.

## Images

Her own photos, always, as on the mood board: the pod and its door, the treatment bed, wood cladding, treatments in progress, Lauren in the garden. Warm, soft daylight, unhurried.

- Photos come from Lauren's own photoshoot (originals in `client-docs/photos/`), served as WebP at the size each screen needs.
- White text over photos only with the olive scrim.
- Avoid stock photography, glossy clinical close-ups, before-and-after grids, and anything busy.
