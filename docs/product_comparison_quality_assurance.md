# Four-brand product comparison — quality assurance

Prepared December 18, 2026. This is a separate catalog reference layer. Existing historical competitive research and client reports are retained.

## Coverage and price verification

The source reconciliation retains 454 discovered official product pages and 761 size, flavor or pack offers: Dizzy Creek 35/41; Pat LaFrieda 128/288; Master Purveyors 21/36; Snake River Farms 270/396. All 35 Dizzy Creek products are available as comparison anchors, including products without a competitor match or a usable weight. Gift cards and other nonfood listings found in the peer catalogs remain in the full catalog without a food unit price.

Every offer's current pack price was checked against a second representation on the same official website: 720 Shopify catalog/product-page checks and 41 Dizzy Creek structured-offer/page-state checks. A separate official product JSON endpoint corroborated both current and reference prices for 162 variants across 103 products carrying reference-price data. These are consistency checks within the seller's sources; they are not independent confirmation of seller claims or realized transactions.

Standard price uses the published regular/reference price where it exceeds the current selling price, otherwise the currently listed pack price. Both fields and the basis remain visible. No coupon, negotiated wholesale price, shipping charge or assumed tax is added. Third-party marketplace prices are excluded.

## Weight normalization

662 offers have a documented point weight or bounded weight range. Unit prices are recalculated from preserved pack prices and net contents. Shopify shipping-weight fields are never used. Complete bundles use all stated components, including quantities inside each package; mixed bundle prices are not attributed to individual cuts. Ranges invert the denominator correctly: pack price / maximum weight is the lower unit price.

The final description-level review added 48 documented weights beyond the initial field extraction, including Pat LaFrieda’s 10 lb brisket, complete steak bundles, six-frankfurter net pack weight, and Snake River Farms’ complete sausage packages and roast ranges. Wines explicitly sold separately are excluded from steak-flight contents. A bone-in/boneless text conflict on one six-pack remains disclosed in its calculation reference.

The review specifically checked nested filet packages, two-portion seafood packs, snack bags, multi-patty boxes, Master Purveyors sampler component sums, and all Dizzy Creek case/share/bundle specifications. Three Dizzy Creek chef-selected bundles have incomplete weights and retain only their published pack price. A Pat LaFrieda patty variant states both 2 × 6 ounces and 0.7 pounds; this inconsistency is disclosed and its unit price is withheld. Average and estimated packaged weights are labeled and are not represented as delivered measurements.

The remaining 99 offers include nonfood items and products with unverified or conflicting weights. They are retained, not assigned a guessed denominator. A statement that weight is not verified does not assert that the seller never publishes it elsewhere.

## Matching and apparent gaps

Matches use cut family and species (including explicitly labeled brisket flat/point portions for a whole-brisket reference), with preparation, grade, aging, bone and pack differences disclosed. A grade filter or cut-family match does not establish exact product equivalence. Corporate, conditional and free promotional offers are retained in the full catalog but excluded from general comparisons.

Official catalogs, pagination, product sitemaps, relevant collection/wholesale pages, linked brochures and targeted public searches were reviewed. Pat LaFrieda's linked wholesale brochure provides several cut mentions without public prices. Master Purveyors distributor/marketplace references and historical ground-beef mentions remain separate. Stale search snippets, restaurant dish prices, and non-equivalent cuts were not substituted into retail comparisons. A negative public-listing result means no listing was located within this reviewed scope; it does not establish inability to supply privately.

Public discovery cannot guarantee every unpublished, unindexed, login-only or future product. The page is an observed snapshot, not an automatic live feed. Source links and observation times remain with each offer.

## Application checks

The automated validation reconciles every public-feed variant and all Dizzy Creek anchors, verifies unique records and source fields, recomputes every available unit price using decimal arithmetic, and checks documented exceptions. The web tests also cover search, complete retention, species matching, restricted offers, nested package quantities, and CSV source fields. Existing national/New York/New Jersey benchmark data and financial calculation tests remain part of the regression suite.

Desktop Safari review confirmed the page loads, exposes all 35 product choices, renders ground-beef and chuck comparisons with original pack prices, and searches all 761 offers. Additional visual and production checks are recorded in delivery.json. No claim is made that every external source link or every mobile device was manually tested.
