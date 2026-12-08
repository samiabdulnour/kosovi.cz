# kosovi.cz

New website for **Daniela a Martin Kosovi**, a porcelain studio in Prague. It replaces the 2020 WordPress/WooCommerce site at kosovi.cz (hosted on Wedos). Online sales are very low. The redesign has one job above all: present the two of them as a creator duo and make their work easy to understand and order.

The owner of this repo is Sami (architect, iOS developer). He makes the design and content decisions. Ask him whenever a fact, price or decision is missing.

**Talk to Sami in Czech.**

## The core idea

Two trained artists, one studio. Martin Kos is the craftsman of the two (potter, ceramics school in Bechyně), Daniela Kosová studied at UMPRUM. **They founded the brand in 1995 with the blue-and-white porcelain**, which is what people know them for: it has its own clientele and still sells. For several years Martin threw the pieces and Daniela painted them. **In recent years Martin makes all of it himself**, and Daniela works on her own art. Martin is also turning more to his own art. (Source: Sami, October 2026.)

- The site presents mainly the blue-and-white porcelain, then the art of both of them.
- The homepage leads with the two of them and the blue-and-white porcelain, not with a product grid.
- Daniela's art (decors, design, paintings, tiles, sculpture) is poorly presented on the old site; give it a proper gallery-level presentation. Martin's own work (tea sets, teapots, vases, mugs with relief decoration) the same way, with "cena na dotaz" where a price is not set.
- Every product says who made it: the line, the artist pages and the data (`makers`). The product page itself shows no maker credit (Sami, November 2026).
- Lead with 12 to 20 signature pieces. The full catalogue (about 416 items) sits behind them.

## Stack

- **Astro** (current stable, pinned), static output, TypeScript strict. Node 24 LTS (`.node-version`).
- Content collections in `src/content/` with zod schemas.
- `astro:assets` `<Image>` for all imagery. Never ship raw originals.
- Plain CSS with custom properties. No CSS framework, no UI framework unless a feature truly needs one. The cart is a small vanilla TS island.
- **Hosting: Cloudflare Pages**, a preview URL per branch. One Pages Function for orders. If Cloudflare now recommends Workers static assets over Pages for Astro, say so and propose the switch before doing it. (It does, as of 2026. Proposed to Sami, not switched. `wrangler.toml` is ready but not connected.)
- **Previews until Cloudflare is connected: GitHub Pages.** `main` deploys to `https://samiabdulnour.github.io/kosovi.cz/`, every pull request to `.../pr-preview/pr-<n>/` with the link in a PR comment (`.github/workflows/preview-*.yml`, branch `gh-pages`). The build reads `SITE_URL`, `BASE_PATH` and `PUBLIC_PREVIEW_LABEL`, so every internal link goes through `withBase()` from `src/i18n/utils.ts`. Previews get `noindex`.
- **Email: Resend**, called from the function.
- **Analytics: Cloudflare Web Analytics** (cookieless). No third-party trackers, so no cookie banner.
- Spam protection on forms: honeypot field plus Cloudflare Turnstile.

## Target layout

```
src/
  content/
    products/          # one file per product
    pages/             # long-form page copy (cs + en)
  assets/products/     # imported images, one folder per product slug
  components/
    wire/              # preview-only placeholders and notes, removed before launch
  layouts/
  pages/               # routes, see "Pages" below (thin, they render views)
  views/               # page bodies shared by cs and en routes
  lib/                 # products helpers, Czech typography (cz, formatCzk)
  config/              # shipping.ts, order.ts, site.ts, lines.ts, facts.ts
  i18n/                # UI strings cs/en, route map cs/en
functions/api/order.ts # order endpoint
scripts/import-wp.ts   # one-off migration from the old site
scripts/data/          # raw JSON dump from the old site (committed)
public/_redirects
TODO.md                # open questions and missing facts
```

## Commands

```
npm run dev            # Astro dev server
npm run build          # must pass before every commit
npx astro check        # type check (also npm run check)
npm run import         # runs scripts/import-wp.ts offline from scripts/data
npm run import -- --fetch  # downloads fresh JSON and images from the old site first
npx wrangler pages dev # local run with the order function
```

## Phases

Work one phase at a time, on its own branch. Stop at the end of each phase and summarise what was done and what is missing.

1. **Scaffold.** Astro project, Cloudflare config, base layout, CSS tokens placeholder, i18n setup (cs default at `/`, en at `/en/`).
2. **Import the old content** (details below).
3. **Design plan.** Done by Sami: `docs/design/kosovi_navrh_01.pdf` (see "Design direction"), applied to the preview in October 2026.
4. **Pages and product templates.**
5. **Cart and order flow.**
6. **English version** of the core pages.
7. **Redirects, SEO, launch checklist.**

## Phase 2: import from the old site

The old site is read-only for us. Never log in, never write to it.

- Products via the public WooCommerce Store API: `https://kosovi.cz/wp-json/wc/store/v1/products?per_page=100&page=N` (names, prices, categories, images, stock, permalinks).
- Pages via `https://kosovi.cz/wp-json/wp/v2/pages` (O nás, legal pages).
- If the Store API is disabled, report back before falling back to HTML scraping.
- Save the raw responses to `scripts/data/` so the import is reproducible offline.
- Download original-size images into `src/assets/products/<slug>/`.
- Write one content file per product. Store the old permalink in `oldUrl`.
- Import text as-is. Do not rewrite, translate or "improve" anything during import.
- Finish with a report: product counts per line and category, products missing images, products with no description (expected: almost all), anything odd.

Old shop counts for sanity checks: 294 modrobílý porcelán, 37 Martin, 85 Daniela.

**Done (phase 2).** The Store API works; the import matched all counts. Report in `scripts/data/import-report.md`. Images are the largest size WordPress serves; 48 of them WordPress had scaled to 2560 px on upload, the camera originals (about 150 MB) were not downloaded. Each product owns `src/assets/products/<slug>/01.jpg…`, even where the old shop reused a photo, so swapping a photo touches one product only. Re-running the import overwrites `src/content/products/`, so after hand edits start (featured, makers, fixes) stop re-running it or teach it to keep them. Removed on Sami's request (November 2026): the mini mugs bike forever, ski forever and wing foil forever; their old URLs need redirects in phase 7. The day-and-night mugs are one product each, like the large one (Sami, November 2026): the day side (the sun in a window) first, the night side second; the old shop's separate day-side products (úzký, široký and mini "se sluncem 2") were folded into them and their old URLs need redirects to them in phase 7; the mini "s noční kočkou" is now "mini hrnek den a noc". Three vases of Martin's with no old shop entry were added from Sami's photos (November 2026): `vaza-s-dulky`, `vaza-modra-se-zlatym-okrajem`, `vaza-s-teckami`, each titled "Váza", with no price or sizes written (Sami, November 2026). Daniela's 35 products in her three categories carry Sami's new photos (50, November 2026), in the same number and order as before. `cajova-souprava-1` carries Sami's new photo (November 2026), its ochre backdrop extended above and below to the listing tile's format, so the tile shows no grey bands (Sami, November 2026; `scripts/align-photos/extend_backdrop.py`, the original in git history). The close-up of the strainer in `konvice-s-dekorem` (its third photo) was removed (Sami, November 2026). Martin's teapots all face one way, the spout at the right: the photos of `konvice-bila`, `konvice-modra-s-plastickym-dekorem`, `konvice-zelena-2` and `konvice-zelena-s-plastickym-dekorem` are mirrored (Sami, November 2026; the originals are in git history). A product without a photo stays off the site until it has one (`getProducts`, Sami, November 2026: the shot glass with two hearts); its old URL needs a redirect meanwhile.

## Product schema

```
title: string
slug: string                 # keep the old slug
line: "spolecna" | "martin" | "daniela"
category?: string            # see categories below; 2 old products have none
subcategory?: string         # old shop subcategory slug (size, shape)
makers: { thrownBy?: "martin", paintedBy?: "daniela" }  # per-product override; empty = line default in src/config/lines.ts
price: number | null         # CZK; null = "cena na dotaz"
stock: number | null         # null = in stock, quantity not tracked by the old shop
featured: boolean            # signature pieces, Sami picks them
catalogNo?: string
dimensions?: { heightCm?: number, diameterCm?: number, volumeMl?: number }
sizes?: { label: string, value: string }[]  # the old site's sizes as listed (Daniela's pieces); shown in place of dimensions
technique?: string
care?: { dishwasher?: boolean, microwave?: boolean }
images: { src: image, alt: string }[]
options?: { name: string, values: string[] }[]  # customer choices, e.g. eye colour
description?: string
oldUrl?: string
```

Unknown values stay empty. Never guess dimensions, volumes, techniques or makers. List the gaps in `TODO.md`.

Old categories. Modrobílý porcelán: hrnky, podšálky, talíře, misky, mísy, konvice rovné, konvice kulaté, cukřenky, mlíčenky, bábovky, panáky. Martin: čajové soupravy, konve solitéry, vázy, hrnky s plastickým dekorem. Daniela: dekory, design, obrázky, obklady.

## Pages (Czech first)

Keep old URLs wherever the page still exists, so fewer redirects are needed.

| Route | Content |
|---|---|
| `/` | After the second `docs/design/kosovi_homepage.pdf` (Sami, November 2026): a row of two pictures on colour fields (`topRow`), 77 points under the header's baseline: Sami's video of a hand painting a face on a plate (silent, in a loop, H.264 MP4 and VP9 WebM at 576 × 960, its first frame the poster; it does not start for `prefers-reduced-motion`; where a phone holds the first start back, it is tried again when the video can play and at the first touch; no stop button, Sami, November 2026) and the black teapots on orange, a navy field (#00154c) between them; the video opens Daniela's page, the teapots Martin's, with the name on hover like the photographs (Sami, November 2026). Then six rows of photographs across the whole width, about 28 points apart, placed as in the PDF (`mosaic` in `src/config/home.ts`, `src/components/Mosaic.astro`), each opening its author's part of the site (Daniela's page, Martin's page, or the blue-and-white e-shop) and showing the author's name in its top corner only on hover, only where a pointer can hover (a touch screen keeps the hover after a tap); touch screens show no names (Sami, November 2026). The first of them is the blue-and-white porcelain on a green band (#84c6a1): the dinner set and the teapot with fish. On phones, where the photographs stand one under another, the bowl with the apple is the fourth and the colourful bowl comes before the stacked tea set (`phone` on a mosaic item, Sami, November 2026). The former band of five mugs with prices and the breakfast photo are gone. No claim: the PDF has none (the text is in git history) |
| `/kolekce/`, `/kolekce/<line>/`, `/kolekce/<line>/<entry>/`, `…/<n>/` | E-shop. "Modrobílý porcelán" in the menu opens the blue-and-white line's first listing (its kinds mixed). Its menu is tabs with a size chart (`docs/design/kosovi_eshop_2.pdf`). Martin's line has three categories, Vázy, Konve a čajové soupravy and Hrnky s razítkem, after the photos Sami chose for them (Dropbox, November 2026), and its listings open with its tabs in one row under the header, as on the product pages, with no ochre band (`tabs` in `src/config/lines.ts`; Sami, November 2026). Daniela's line likewise has three categories after her photos in Dropbox, Obtisky, Obtisky na cibulák and Autorské hrnky (the square tray 2 under Obtisky; the four heart bowls, `miska-srdce-1`–`4` from the old shop's Design, with Sami's photos on pink and the old site's names, prices and sizes, as Obtisky's sixth row, all of it on one page, Sami, November 2026; in Obtisky and Obtisky na cibulák the photos' backdrops take turns, sand first, the other colour running in diagonals over the five columns, never two under each other or side by side, in the order of `slugs`), the rest of her work to come later, with her tabs in one row the same way (Sami, November 2026). Menus are mapped onto the old shop data in `src/config/lines.ts`; 26 products a page. Under every listing, after the page numbers (midway between the products and the band, closer than under a product page, Sami, November 2026), the product page's pale green band (`RelatedBand.astro`) with five pieces of the same kind from the other two parts of the e-shop, so the three lead to each other (Sami, November 2026: Martin's teapots under the blue-and-white Konve, Daniela's plates under Talíře), each group's heading opening the listing its pieces come from, or the maker's page for a whole line; up to three pages, each made like the first (three of Martin's and two of Daniela's, say), paged with arrows at the band's edges (Sami, November 2026; phones show two pieces at a time, and tablets and phones one heading "Další" over all the groups; Daniela's plates come from both her decal tabs); paired by kind in `src/config/crosslinks.ts` (a tab's kinds take their tab's band). Line slugs: `modrobily-porcelan`, `martin-kos`, `daniela-kosova` |
| `/produkt/<slug>/` | Product page (same URL as the old site) |
| `/martin-kos/`, `/daniela-kosova/` | Martin's page after `docs/design/kosovi_martin.pdf` (Sami, November 2026): no page title under the header, his e-shop categories as tabs in one row where his listings and product pages have them (Daniela's page likewise; Sami, November 2026), then five rows of photographs on colour fields across the whole width, as on the homepage (`mosaic` in `src/config/artists.ts`, `src/components/Mosaic.astro`), the first row where the listings' first products stand, each photo with the PDF's label as its caption on hover ("Vázy s vážkami" for the PDF's "váškami"). Every photo opens its category in his part of the e-shop (vases, teapots and tea sets, stamped mugs), like the homepage; the thin-walled cups, in none of them, open nothing for now (Sami, November 2026). On phones the vase with tulips is the third photograph (Sami, November 2026). Daniela's page after `docs/design/kosovi_daniela.pdf` (Sami, November 2026; it replaces `kosovi_daniela_martin.pdf`), built the same way, the labels the PDF's ("Kachličky do kuchyně" for its "kuchině"); the photos labelled Obtisky and Obtisky na cibulák open those categories, the rest nothing until their categories come (Sami, November 2026) (`src/views/ArtistPage.astro`, layout and photos in `src/config/artists.ts`). Old URLs. The older "Volné" pages (`…/volna-tvorba/`) stay but nothing links to them |
| `/o-nas/` | After `docs/design/kosovi_o_nas.pdf` (Sami, November 2026; the header in it is the old one), no page title under the header (Sami, November 2026): "Manželé Kosovi" on an olive field (#d6cf93) over the left half, the couple's photograph filling the right half to the screen's edge (Sami's screen, November 2026; without the sentence "Modelování, texty nebo malba."), "Modrobílý porcelán" on white with the studio's Instagram video of a porcelain flowerpot thrown on the wheel beside the text, upright 3 : 4 in the right column about 63.5–90.7 % across, from the first paragraph down (Sami, November 2026; kept on the site silent as MP4 and WebM at 480 × 854, the best Instagram gives, playing in a loop while on screen, not for `prefers-reduced-motion`), then both biographies side by side on a blue (#a6d3ff) and an orange (#ff8a00) field meeting in the middle, each across the whole width; section names in capitals at 17 px, the text in Claristik at 24 px on 28, tracked 2 % (`src/views/AboutPage.astro`); on tablets the text 2 px smaller wherever it appears (O nás, Kurzy, Kontakt); on tablets and phones the section names at a product name's size and one empty line under the biographies' names (Sami, November 2026). The text is Sami's from the PDF, the biographies Daniela's and Martin's own, with typing errors and punctuation corrected and the praise toned down (no superlatives, Sami, November 2026). (Replaces the former `/jak-vznika/` page.) |
| `/kurzy/` | Workshops decorating porcelain, for 4–10 people, on request by e-mail or phone: Sami's text (November 2026) in the type of O nás, like Kontakt (no page title, the section name "Kurzy" in capitals, the text in Claristik), half the width; under it a row of four photographs from the studio's Instagram across the whole width, touching each other with no field between (Sami, November 2026), each opening its post, with no caption on hover (Sami, November 2026; the pictures are kept in `src/assets/pages/kurzy/`, so the page loads nothing from Instagram; the video post shows a frame of the video) |
| `/kontakt/` | Contact without the street address; workshop visits only by arrangement on the phone (Sami, November 2026). In the type of O nás (`.essay` in `src/styles/base.css`): no page title under the header, the studio's name as a section name, phones, e-mail and the note on visits in Claristik; no line on courses (Sami, November 2026). The footer keeps the address (Sami, November 2026) |
| `/kosik/` | Cart and order form (old URL), no page title under the header, no frames round the form's groups; Doprava: Zásilkovna 200 Kč to a pickup point the customer picks in Zásilkovna's widget ("Vybrat výdejní místo", the widget's script loaded only on that press, `PUBLIC_PACKETA_API_KEY`, which previews do without), PPL 200 Kč, or Osobní odběr v dílně v Dejvicích 0 Kč with "Pouze po předchozí domluvě" and the phones on a second line in Claristik (Sami, December 2026); Platba: by transfer with a QR code sent by e-mail (Sami, November 2026). The shipping choice works already, the rest of the form waits for phase 5. Until phase 5 it shows how many pieces the browser holds and a button to empty the cart |
| `/objednavka-odeslana/` | Confirmation |
| `/obchodni-podminky/`, `/ochrana-osobnich-udaju/`, `/reklamace-a-odstoupeni/` | Legal. Sami supplies or approves the text. Nothing links to them until they have it (Sami, November 2026) |

English at `/en/...` for home, e-shop listings, artist pages, about, contact. Product pages in English can come later.

**Product page must show:** price or "cena na dotaz", size and volume, technique, care (dishwasher, microwave), a note that every piece is handmade and varies slightly, 4 to 6 large zoomable images including a scale shot and a detail of the painting, related pieces from the same set.

**Product page layout:** `docs/design/kosovi_detail_produktu.pdf` (Sami, November 2026; it replaces `kosovi_eshop_produkt.pdf`), `src/views/ProductPage.astro`. Under the header the e-shop's tabs (`ShopTabs.astro`), then the photo (666 × 501 at 1512, two and a half listing columns from the second column, whole photo, each links to a large version; where the photo's format leaves the box's sides empty, they carry the photo's own edge colours sampled at build time and the photo's edges fade into them, `src/lib/edges.ts`, until Sami extends the backdrops, except where the piece reaches the photo's edge: that photo stays in its own format, the sides white, so its colours do not run out in streaks (Sami, November 2026); further photos under it) and from 70.5 % across: at the top the name, the price under it, quantity and "Vložit do košíku" on ochre (`--color-ochre`, #cba647; once the piece is in the cart the button becomes "Otevřít košík", a link to the cart, until the quantity or an option changes, Sami, December 2026; asking by email where the price is on request or the piece is sold out; the dinner set says "Jídelní soupravy jsou na objednávku" in the price's place and its button "Chci objednat" opens an e-mail, Sami, November 2026); at the photo's foot a short text in Claristik 14 px, broken after its first sentence (`src/config/descriptions.ts` per kind; Sami's mug text from the PDF, the others drafts from the source facts; Martin's pieces keep their old descriptions, except the stamped mugs, which carry Sami's text "Porcelánový hrnek ručně točený s autorským razítkem. Každý hrnek z této edice má originální motiv i odstín." with "Hrnek můžete vkládat do myčky, mikrovlnné trouby i ledničky." on a line of its own, their sizes only in the list, as the old site gives them (7,5 cm, not rounded; Sami, November 2026); Daniela's show the old site's sizes once, unrounded, in the list of sizes (`sizes`) and not again in the text, the cups and saucers with Sami's text "Cibulákový hrnek s podšálkem s autorským dekorem.", Sami, November 2026), Výška, Průměr (the PDF's "Šířka", Sami, November 2026), Objem and Katalogové číslo (no "100% porcelán" any more, Sami, November 2026), a rule, the note on sizes (neither on Daniela's pieces, Sami, November 2026). No maker credit, no drawing (Sami, November 2026). The kinds of the open tab (on Martin's pieces his three categories, the piece's own underlined, Sami, November 2026) sit on an ochre panel in white from the screen's edge to 10 points short of the photo, as tall as the photo, the product's kind underlined (the dinner set's three plates as one entry, "Jídelní souprava", Sami, November 2026; `listEntries` in `src/config/lines.ts`); it stays hidden and slides out from the side when the pointer comes over its place or a link in it takes the focus (Sami, November 2026); without hover (touch) it stays out. Below 60rem (tablets and phones) there is no panel: on phones the blue-and-white tab's kinds stand in the ochre band at the top, beside the tabs; on tablets (48–60rem) the blue-and-white pieces get the listing's ochre band instead, the tabs in a row and the ruler with the drawings, the piece's kind filled (Sami, December 2026); the photos come first, the further ones in one row after the first, one at a time, swiped or paged with arrows in the margins (Sami, December 2026), and the name, price, button, text and sizes after them (Sami's comments on the PDF previews, November 2026). Under all that, on a pale green band (#f1fde1, Sami, November 2026; it was light blue, #cbe2f7, and before that green, #96c19d) across the whole width, five tiles (Sami, November 2026): "Ze stejné sady" is the same kind with a similar decor, a motif in common ("s andělem na kole" goes with "s bicykly", "s jízdním kolem" and "s andělem"); "Se stejným dekorem" is the same decor on other kinds, at least two tiles when there are, and no heading when the decor is on one piece only. The tab's other pieces fill whatever is left of the five under "Další", after the other two, on every product (Sami, November 2026: the plates had no strip); Martin's and Daniela's pieces show their related pieces under "Další" alone, with no "Ze stejné sady" (Sami, November 2026). Up to three pages of five, each built the same way, run in one row and are paged with arrows at the band's edges (swiping too on touch screens), a group's heading staying at the row's left while its tiles are in view and leaving with them, so it never runs over the next group's heading (Sami, November 2026); phones show two at a time, and tablets and phones one heading, "Další", over them all (`RelatedBand.astro`, Sami, November 2026). Motifs: `decorMotifs` in `src/lib/names.ts` (synonyms such as kolo, bicykl, jízdní kolo). Martin's pieces, except the stamped mugs, and Daniela's have no cart: their button is "Zeptat se na produkt", an e-mail with the piece's name and the link to its page, and where Martin's have no price none is written (Daniela's two pieces made to order keep "Cena na dotaz") (Sami, November 2026; `askOnly`, `showsPrice` in `src/lib/products.ts`). Until the order flow, the button stores `[{ slug, qty, options }]` in `localStorage` (`kosovi-cart`) and the header's badge shows the sum of pieces.

## Order flow (no online payment)

The studio has no card payments. Customers send an order, the studio confirms it, the customer pays by bank transfer (or on delivery if offered).

- Cart in `localStorage`. Order form: name, email, phone, address, shipping method, note, agreement to the terms.
- `POST /api/order`:
  - validate input, check Turnstile and honeypot
  - recompute every price server-side from product data generated at build time; never trust prices from the browser
  - create a numeric order number usable as variabilní symbol (counter in a KV namespace `ORDERS`), and store the order in KV as a backup
  - email the studio (`ORDER_TO_EMAIL`) and the customer
- `config/order.ts` has `ORDER_MODE: "request" | "binding"`. **Sami has not decided yet.**
  - `request`: button "Odeslat nezávaznou objednávku". Customer email says the studio will confirm availability and send payment details.
  - `binding`: the button must clearly state the obligation to pay (Czech consumer law). Customer email includes bank details, VS, and a QR Platba code (SPAYD format) as a PNG attachment, since Gmail does not render SVG. Check that the QR library works in the Workers runtime.
- Shipping methods and prices in `config/shipping.ts`: Zásilkovna 200 Kč (Packeta widget v6, the point's id and name sent as `pickupPointId` and `pickupPointName`), PPL 200 Kč (home delivery or Parcelshop not decided) and osobní odběr 0 Kč in the workshop in Dejvice, only after arranging it first (Sami, November and December 2026); no Česká pošta.
- Payment: by bank transfer with the QR Platba code sent by e-mail, the cart's "Platba" box (`paymentMethods` in `config/order.ts`, Sami, November 2026).
- Secrets only as environment variables: `RESEND_API_KEY`, `ORDER_TO_EMAIL`, `BANK_IBAN`, Turnstile keys. Never commit them. `PUBLIC_PACKETA_API_KEY` is public (the widget runs in the browser) but also comes from the environment. Resend needs DNS records on kosovi.cz, which waits for DNS access.

## Copy rules (Czech)

If `.claude/skills/propagace/` exists, follow it for every piece of public copy. In short:

- Describe, don't praise. Facts persuade: technique, material, temperature, who made it.
- Banned: "unikátní", "jedinečný", "100% originál", "nejkvalitnější", "špičkový", any superlative or sales cliché.
- No em dashes. Commas and full stops. No exclamation marks. No emoji.
- Vykání when addressing customers.
- **Homepage claim (Sami's decision):** abstract, not technical, measured praise is allowed there. It carries three things: the blue-and-white porcelain, the art of both, and handmade work with decades of experience behind it. The banned-words list still applies.
- **Never invent facts.** Use only the source facts below. Where something is missing, write `TODO(fakta): what is needed` and add it to `TODO.md`.
- Czech typography: „uvozovky“, a non-breaking space after one-letter words (k, s, v, z, o, u, a, i) and between number and unit (`4 000 Kč`, `1 380 °C`), a non-breaking space as thousands separator, an en dash for ranges.
- UI microcopy: plain verbs, sentence case, buttons say exactly what happens.

## Source facts

From the current O nás page. These are the only facts copy may use.

**Porcelain:** thrown on the potter's wheel, which is unusual for porcelain. Fired up to 1380 °C. Blue-and-white pieces decorated with cobalt, under the glaze or in the glaze, fired together with the porcelain, so the decoration does not wear off. Dishwasher and microwave safe.

**Porcelain, from Sami's O nás text (November 2026):** technical porcelain, the material once used for electrical insulators. Two firings: the first in an electric kiln; then the piece is painted by hand with wax, dipped in cobalt and then in a clear glaze; the second firing, at 1380 °C in a gas kiln, fuses the layers. Can be used as an oven dish, in the dishwasher and in the microwave.

**Martin Kos:** born 1959 in Hradec Králové. Both parents were ceramicists. Apprenticed as a potter in Týniště nad Orlicí. Graduated from the ceramics school in Bechyně, as did his parents and his grandfather. Worked at ÚVD Keramo Praha, independent since 1987. Learned to throw porcelain and has worked only in porcelain for over 25 years.

**Daniela Kosová:** born in Bratislava. Studied ceramics at SUPŠ in Bratislava, then at UMPRUM in Prague. Trained in Andrej Rudavský's studio and in the porcelain factories in Dubí and Duchcov. Decorates underglaze (fired at 1390 °C), in-glaze (1250 °C) and overglaze including gilding (800 °C). Work in the collections of UPM Praha, Alšova jihočeská galerie, Slovenské centrum dizajnu in Bratislava, the museum in Darney (France), Porvoo (Finland), and private collections.

**Brand:** founded in 1995 with the blue-and-white porcelain. For several years Martin threw and Daniela painted; in recent years Martin makes it all. Both have worked in the visual arts for decades.

**Courses, from Sami's text (November 2026):** workshops decorating porcelain in the studio, where everyone decorates porcelain to their own taste; also for a group of friends or colleagues; booked by e-mail or on the phone (728 717 232); 4 to 10 people.

**Studio:** Na Vlčovce 6, 160 00 Praha 6. +420 607 635 393, +420 728 717 232, danielakosova@gmail.com. Courses in ceramics and porcelain on request. Workshop visits only after arranging them on the phone, and the contact page leaves out the address (Sami, November 2026).

**Third-party, confirm before use:** Galerie Svatoš describes Martin as a third-generation potter and mentions his thin-walled porcelain perforated with small holes, giving the translucent cups a lace pattern.

## Design direction

- **The design is `docs/design/kosovi_navrh_01.pdf`** (Sami, October 2026; the comments in it say where each block links). It overrides the earlier "avoid" list where they disagree.
  - Header (the second `docs/design/kosovi_homepage.pdf`, Sami, November 2026, on every page): "Porcelán Kosovi" on the left, opening the homepage; the menu on the right, about 59 points apart: Modrobílý porcelán (the blue-and-white e-shop), Daniela (her page), Martin (his page), O nás, Kurzy, Kontakt, and the language switch "EN" (on English pages "CZ", to the same page in the other language). All of it at the size of the rest of the site (`--step-0`), not the PDF's 16 px (Sami, November 2026; `Header.astro`). On tablets the header and the e-shop's category tabs (`ShopTabs.astro`) are at the footer's size (`--step-footer`); on phones the header is at a product name's size, its items one under another at the left under the studio's name, spaced like the footer's lines, and on every page but the homepage folded behind a three-line button at the right that unfolds them (Escape folds them again) (Sami, November 2026). The item a page belongs under is underlined: Daniela and Martin for their pages and their parts of the e-shop, their product pages included, Modrobílý porcelán for the rest of the e-shop (`section` on `Base`). Košík with its count badge joins the menu only while something is in the cart (the badge as tall as the capitals, Moment's 0.67 em, standing on the baseline; the figure centred with `text-box` trimming where the browser has it). White on every page, the e-shop included, no rule under it (Sami, November 2026). On the homepage it stays in view while the page scrolls, its text alone, always black, with no white behind it, on computers, tablets and phones alike (Sami, November 2026). The page title sits under the header on the label line (`--label-start`), except on O nás, Kontakt and Košík, which have none (Sami, November 2026).
  - Everything in one size, bold, capitals (CSS `text-transform`, the source text stays in sentence case). Typeface: Moment, Sami's own variable font (November 2026; weight axis 100 Regular to 200 Bold), all of it at weight 125, the e-shop captions' (`--weight`, `--weight-medium`), capitals tracked 0.085em, measured from Sami's sample (`--tracking`), self-hosted (`src/assets/fonts/`, `src/styles/fonts.css`). In both fonts the hhea metrics equal the OS/2 typo metrics (ascent 800, descent 200, gap 200), so Safari places lines as Chrome does (it had set Claristik 0.1 em lower than Moment, and the captions' line spacing looked uneven on iPhones, Sami, November 2026). About 14.5 px on a 1512 px wide screen (`--step-0`: eshop.pdf's 12.5 px plus 2 px for Moment, Sami, November 2026); the product captions are the same size, the name, the price and the large photo's caption alike (`--step-caption`, Sami, November 2026).
  - Text in small letters in the e-shop (the decor under a photo, "vyprodáno", the note on sizes) is Claristik clarendon, Sami's own Clarendon (November 2026, `--font-serif`, `src/assets/fonts/`). Capitals stay Moment.
  - Photographs sit on flat colour fields (`--field-*` in `src/styles/tokens.css`). Product tiles fill with the edited portrait photos and show older ones whole (`object-fit: contain`).
  - E-shop menu of the blue-and-white line (`docs/design/kosovi_eshop_vektory.pdf`, Sami, November 2026, after `kosovi_eshop_2.pdf` and Sami's screens): an ochre band (#cba647, the photos' backdrop; Sami keeps it for now) across the whole width under a white header, in white, laid out as in the PDF at 1512 and scaled with the page, ending 88 points under the floor (Sami's screen): the line's name at the left, opening the line's first listing, the e-shop's main page (Sami, November 2026), its capitals from the 30 cm tick down, and the note on sizes ("Všechny míry jsou pouze orientační…") at the right on the same line (Sami, November 2026); the tabs as a list at the left from the ruler's 20 cm tick (Hrnky, Talíře, Misky a mísy, Konve, Cukřenky / a mlíčenky on two lines, Ostatní a line apart, the open tab underlined; plates and bowls are two tabs; "Konve" for the teapots, Sami, November 2026); from the ruler (197 points right of the page's margin) to the screen's edge the open tab's kinds (pointing at or tabbing to another tab shows its kinds instead until the pointer leaves the band, Sami, November 2026; pointing at a piece in the listing under the band shows its tab's drawings with its own kind filled, until the pointer leaves the pieces, not on touch, Sami, December 2026); on the line's first listing, with no tab open, the ruler and the floor stand empty until the pointer shows a tab's drawings on them, except on phones, the band as tall as with drawings (Sami, November 2026) as Sami's white line drawings to scale (1 cm is 8.88 px at 1512), each where the PDF puts it, standing on a white floor line, with short 10, 20 and 30 cm ticks at the left and their figures under them; the name under each drawing and its size wherever the data has one (Sami, November 2026; the PDF gives the teapots' only); the plates of the dinner set share a line and the name "Jídelní soupravy" over their own (`sets`), close under the floor so the band is as tall for the plates as for every other tab, and each opens the dinner set, made to order (Sami, November 2026); plates and saucers are drawn from above; the 30 cm tick at its true height, a little above the PDF's (Sami, November 2026) (`src/components/ShopMenu.astro`). Drawings in `src/assets/silhouettes/` (viewBox in cm, `data-axis`, `data-floor`, `data-x`), cut out of the PDF by `scripts/silhouettes/pdf_vectors.py`; the bowls from `docs/design/kosovi_misy.pdf` by `scripts/silhouettes/misy.py`, the fruit bowl (Mísa na ovoce, a kind of its own) first and the rest spaced as there, the drawings at 78 % of the PDF's size round their axes, so they stand at about their height in the data as the mugs do and no longer look much larger than the mugs (Sami, December 2026). The drawings are filled with the band's colour, and the chosen kind with `--color-select` (#00154c), and so is a kind under the pointer, while its inside (the opening of a cup or a jug, a bowl's rim, the top ellipse of a bábovka, the espresso saucer; class `i`) keeps the band's colour; plates and saucers fill whole (Sami, November 2026). The espresso cup keeps its drawing from `kosovi_eshop_2.pdf` (Sami, November 2026). The tabs sit a little further from the header (Sami, November 2026), on listings and product pages alike. From tablets up, wherever the tabs are not the ochre band, the tabs row of the product pages, the makers' pages and their listings (`ShopTabs.astro`) starts under the header's first item and keeps the header menu's gaps, not spread to the page's edge (Sami, November 2026). The tabs start as far under the header everywhere, in the ochre band and in the tabs rows alike (`--tabs-top` in `tokens.css`, Sami, November 2026). Martin's and Daniela's tabs stand on a band of their own colour across the whole width, right under the header, the text black: Martin #ff5828, Daniela #fff45f (`band` in `src/config/lines.ts`; on phones the band with the maker's name takes the colour too; on the makers' pages the band runs down to the photos with no white between, the photos where they were; Sami, November 2026). The size under a drawing is the height in the product data (the diameter where there is none), rounded to whole centimetres (Sami, November 2026); the espresso cup has no data and keeps 6 cm; the shot glass shows "4–6 cm" (`size` in `src/config/lines.ts` overrides the data). Kinds go in the PDF's order. A tab without drawings lists its kinds as text in the chart's place. From 64rem, after Sami's screen (November 2026), the band has no line name (the header has it): the tabs in one row, the first (Hrnky) under the header's first item (Modrobílý porcelán, measured in the browser, so it follows the cart joining the header), the last at the page's right margin, the rest spread evenly between (Sami, November 2026); under them the chart from the page's margin to the screen's edge, the ticks at its left and the drawings from about 11 cm in, their gaps 1.12 times the PDF's so the teapots reach the screen's edge (`DESK_START`, `DESK_SPREAD`); the note on sizes at the bottom left under the labels. On tablets (48–64rem) the band's text is at the footer's size, no line name and little room above and below, the tabs stand in one row like the header's menu and the chart under them runs to the screen's edge, each tab's first drawing under the first tab and the ticks half a rem from the screen's left edge, at one scale for every tab (the widest tab from its first drawing, the teapots, sets it) with smaller labels; the note on sizes stands close under the chart's labels, and the line's first listing shows the empty ruler; phones show no drawings and no note, the line's name over the tabs, the tabs one to a line and the open tab's kinds as text in a second column lined up with the second column of photos, at a product name's size and the footer's spacing (Sami's comments on the PDF previews, November 2026). The makers' pages, listings and product pages get the same ochre band on phones, the maker's name over their tabs (`ShopTabs.astro`), and so does the blue-and-white product page on phones, its tab's kinds in the second column (on tablets it has the listing's band, Sami, December 2026).
  - E-shop (`docs/design/eshop.pdf`): line name on the label line (Martin's and Daniela's lines), the category menu, then five products a row on 260 × 302 tiles, a large illustration (2 × 2, `src/config/shop.ts`) only on the line's first listing and in Ostatní, the bábovka (26 products a page); the line's first listing (no tab chosen) mixes its kinds, one piece of each in turn (Sami, November 2026); every other listing is one plain grid, 25 a page, until its pieces are photographed and get large photos of their own (Sami, November 2026), then the page numbers (no yellow bar, Sami, November 2026). Captions in Moment at `--weight-medium`, grey `#4c4c4c`: the type in capitals with the price beside it (on phones and tablets, below 64rem, the price under the name and the decor, so the narrow tiles keep whole words; on tablets at the header's size, the name as large as the price, Sami, November and December 2026; "vyprodáno" only under the blue-and-white pieces, not under Daniela's and Martin's, Sami, December 2026), the decor (motif, colour) in small letters on the second line, without "Porcelánový" (`src/lib/names.ts`, the data keeps the old titles). The price is as large as the name (`--step-caption`, the body size; Sami, November 2026), the name close to the photo's left edge, the price close to its right edge.
  - Grid alignment: every product card is two grid rows (photo, caption) shared through `subgrid`, so photos in a row end on one line and captions start on one line; the illustration spans three rows of photo and is cropped to fit (`src/components/ProductGrid.astro`). On phones the illustration is a plain block across both columns, its height from its own proportions (Safari sized the shared rows too short and it ran over the next products, Sami, November 2026).
  - Homepage mosaic (`docs/design/kosovi_homepage.pdf`): the rows keep the PDF's proportions on a 1512 wide frame, about 28 points apart; colour fields fill the gaps between photos; on phones the photographs stand one under another, full width, and the fields drop out. The photos are the PDF's own (`src/assets/home/`).
  - Makers' pages (`docs/design/kosovi_martin.pdf`, `docs/design/kosovi_daniela.pdf`): mosaics like the homepage's, their photos the PDFs' own (`src/assets/artists/`), the rows 28 points apart like the homepage's on every page, not Daniela's PDF's 37 (Sami, November 2026).
  - Footer: four columns on the e-shop menu's lines (Sami, November 2026; on tablets three, 2 px smaller: the studio's name, then after one empty line the rights and right under them the language switch; the e-mail and phones on the page's optical centre; the note on visits and the address at the right edge, Sami, November 2026): the studio's name and the Instagram link `porcelan.kosovi` ("IG"); the e-mail, then +420 728 717 232 and +420 607 635 393; the note on visits ("Návštěva dílny je možná pouze / po telefonickém dohovoru" on two lines, as on Kontakt) and the address on one line ("Na Vlčovce 6, 160 00 Praha 6"); the rights with the language switch at the right. The legal links left it while their pages have no text (Sami, November 2026) and come back with the texts, 2 px smaller than the body (`--step-footer`, which grew with it).
  - Product photos are aligned optically within one type (old category and subcategory), `scripts/align-photos/`, run it again on new photos. Mugs (`--by height`): the same height, top and bottom line, the body on one vertical axis. Bowls, plates, teapots, sugar bowls and jugs (`--by width`, since lids and rattan handles make the height unreliable): the same width, the foot on one line; teapots are then shrunk per type so the rattan handle stays inside the listing tile (`--fit-top`). Shot glasses (`--by height --no-shape-cap --axis box`): all the same height, sets of three included, centred on the whole outline. Left as delivered: bábovky and types with fewer than three pieces.
- Subject: hand-thrown porcelain, cobalt on white, two makers. Photography carries the site.
- Avoid: cream background with terracotta accent, rounded SaaS cards with soft shadows, fade-up animation on every section.
- Product images large, zoomable, with a simple lightbox. **Never disable pinch zoom.** The old site did, which is especially bad for detailed painting.
- Quality floor: responsive down to 360 px, visible keyboard focus, `prefers-reduced-motion` respected, Czech alt text on every image, strong Lighthouse scores.
- Current photos are from 2020 and a new shoot is planned. Make swapping images trivial.

## Redirects and SEO

- `public/_redirects`, generated from the import data: `/kategorie-produktu/...` to the new collection URLs, `/daniela-a-martin-kosovi/` and `/modrobily-porcelan/` to `/kolekce/...`, `/kosik/` stays.
- `@astrojs/sitemap`, `hreflang` cs/en, a unique title and meta description per page (no "Archivy" suffix like the old site), OG images.
- JSON-LD: `Product` with `Offer` in CZK, `Person` for both makers, `Organization` for the studio.

## Working rules

- One branch per phase, small commits with clear messages. Ask before merging to `main`.
- `npm run build` and `npx astro check` must pass before committing.
- Pin dependency versions. Add a dependency only with a reason.
- Missing fact, price or decision: stop and ask, or leave a `TODO` and list it in `TODO.md`. Never fill gaps with plausible guesses.
- Keep this file current when a decision changes.

## Open questions (mirror in TODO.md)

- Order mode: request or binding?
- PPL: home delivery or Parcelshop? The studio's Zásilkovna API key.
- Which 12 to 20 pieces are the signature pieces?
- Will Daniela and Martin add products themselves? If yes, add a git-based CMS (Decap or Pages CMS) after launch.
- Courses: length, price, gift voucher (the format and the group size are on the page now).
- Newsletter provider.
- Who holds access to the Wedos hosting, the domain and the WordPress admin?
