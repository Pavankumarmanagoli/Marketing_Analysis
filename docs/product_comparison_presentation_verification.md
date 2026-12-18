# Four-brand price comparison — presentation verification

**Result: PASS for presenting the verified website-price snapshot, with the displayed product and weight qualifications.**

Verified December 18, 2026. Scope: the local four-brand comparison and its 761 catalog offers. Earlier competitive, restaurant, freezer and financial research remains outside this fresh price audit.

## Verification results

| Check | Result |
|---|---|
| Official prices checked in two fresh passes | 761 offers; 1,522 successful price checks |
| Current selling and regular/reference prices | No discrepancies against the recorded website prices |
| Product pages used by the final graphs | All 87 selected offers have accessible official pages and matching product-page prices |
| Per-pound calculations | All 662 available calculations independently recomputed without an arithmetic discrepancy |
| Unambiguous source weight expressions | 494 independently parsed from titles, variants or source-matched description excerpts; zero discrepancies |
| Live bundle component pages | 51 checked; component lists unchanged; 42 complete component calculations independently retotaled without discrepancies |
| Public catalog coverage | No added/removed variants in the three fresh Shopify catalogs; no newly unrepresented product URLs in the four sitemaps or six Dizzy Creek collection routes |
| Web tests | 49 passed |

The first price pass used fresh official public catalog feeds and Dizzy Creek product-page state/structured offers. The second used fresh official product JSON endpoints and a separate fetch of all Dizzy Creek pages. These are two official-source consistency checks, not two independent publishers. Raw responses, times, hashes and row-level results are retained internally.

All recorded product descriptions remained unchanged in both passes. Complex component, case and manually reconciled package specifications retain their source references. Missing or conflicting denominators remain unconverted: 48 food offers have no verified unit-price denominator, and 51 nonfood offers have no applicable price per pound.

## Corrections completed locally

- Updated one Snake River Farms Prime / 1.5-inch New York strip variant from listed available to unavailable after both official representations showed the change. It was not a selected graph offer.
- Excluded half/petite tenderloins from the whole-tenderloin graph.
- Excluded sliced, smoked, cooked and corned alternatives from raw-cut comparison groups.
- Included documented cowboy ribeyes in the bone-in rib-steak group and excluded them from the main ribeye group.
- Moved tomahawk roasts into the prime-rib roast comparison, keeping them separate from single tomahawk steaks.
- Added an approximation symbol for unit prices based on published average/approximate weights. Breed, grade and pack differences are now stated above the graph and in selected-offer cards.

## How to describe the graph to a client

“Each line compares the lowest documented standard website price per pound for each brand and product category, excluding restricted promotions and listings marked out of stock. The selected original pack and source are available below the chart. These are cut-family price references; breed, grade, bone, preparation and pack size can differ.”

Standard price uses the seller's published regular/reference price where present, otherwise its listed pack price. Current selling prices remain separate. For example, Snake River Farms' one-pound ground-beef page shows a $14 reference price and a $12 current selling price. No shipping or tax adjustments have been added to the seller's listed price.

Published weights are specifications, averages, bounded ranges or complete stated component sums, not measurements of delivered orders. Approximate values carry ≈ and published ranges retain both endpoints. Blank prices are not zeros and are not interpolated.

Stew beef, stir-fry beef and flanken short ribs appeared in the broader earlier benchmark through Crowd Cow and Allen Brothers; those prices are not imported into a four-brand line. Their absence from this snapshot does not establish that no supplier can provide them privately.

Dizzy Creek's fresh sitemap contains 26 product URLs and the reviewed collection routes expose 33 slugs. All 35 previously discovered public product pages were separately fetched and price-checked twice; the additional public pages are retained. Sitemap membership alone is not treated as product availability.

## Delivery state

All corrections are local. Nothing was committed, pushed to GitHub or deployed during this audit. The live published dashboard has not received these changes.

Local preview: http://127.0.0.1:8765/?page=catalog

Internal evidence: research/product_comparison/presentation_audit/ — fresh source checks, catalog/sitemap reconciliation, independent arithmetic, component checks, availability correction and final selected-offer page checks.
