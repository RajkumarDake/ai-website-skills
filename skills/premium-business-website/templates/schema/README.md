# JSON-LD examples

Shape references for the JSON-LD component the agent builds from `src/data/business.json` (prompt §13). All values are fictional examples.

| File | Use for |
|---|---|
| `hotel.json` | Hotel / Resort / BedAndBreakfast / Hostel / Motel / LodgingBusiness (change `@type`) |
| `restaurant.json` | Restaurant / BarOrPub / FastFoodRestaurant |
| `cafe.json` | CafeOrCoffeeShop / Bakery / IceCreamShop |
| `localbusiness.json` | Any other LocalBusiness (use the most specific subtype, e.g. EventVenue) |
| `faqpage.json` | FAQ block; text must match the visible FAQ exactly |

Rules:
- Every value must match the visible page and the Google Business Profile.
- No `aggregateRating` / `review` for your own business (self-serving reviews are not eligible and fake ones are spam).
- `starRating` only for an official classification.
- Validate: https://validator.schema.org/ and https://search.google.com/test/rich-results
- `scripts/seo_audit.py` checks presence and core properties on the built site.
