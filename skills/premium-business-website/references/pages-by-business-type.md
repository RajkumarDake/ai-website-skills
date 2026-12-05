# Pages by business type

Every site: Home, About, Contact (with map + booking/enquiry), Privacy, Terms, 404. Then add the type-specific pages below. One topic per page (MPA), clean URLs, internal links between related pages.

## Hotel / boutique hotel / homestay
| Page | URL | Must contain |
|---|---|---|
| Home | `/` | Hero photo + h1 "<Type> in <locality>", Book + WhatsApp pills, highlights, room teaser (3 cards), amenities, dining/experience dark tile, gallery strip, reviews, location + distances, final CTA |
| Rooms | `/rooms/` | All room types as cards: photo, name, size, bed, max guests, view, 4–6 key amenities, "From ₹X/night" (only if the client agrees to show rates), View + Book |
| Room detail | `/rooms/<slug>/` | Photo gallery, description, full amenities list, occupancy, policies summary, rate note, Book (deep link with room code if the engine supports it), WhatsApp with room name pre-filled, other rooms |
| Amenities / Facilities | `/amenities/` | Pool, spa, gym, parking, Wi-Fi, breakfast, airport pickup, accessibility features |
| Dining | `/dining/` | If there's a restaurant: menu highlights, timings, link to restaurant page/menu |
| Gallery | `/gallery/` | Filter chips (Rooms, Property, Dining, Events, Surroundings), lightbox |
| Offers / Packages | `/offers/` | Real offers with dates and terms; honeymoon, long-stay, corporate |
| Events / Weddings | `/events/` | Venue capacities, setups, photo, enquiry form with event date + guest count |
| Location / Things to do | `/location/` | Map, how to reach (airport/station/bus), distances, local guide content (good for local SEO) |
| Policies | `/policies/` | Check-in/out, cancellation, ID, children, pets, smoking |
| FAQ | on Home or `/faq/` | Real guest questions; FAQPage JSON-LD |

Resort additions: experiences/activities pages, villa types, packages with inclusions (meal plans: EP/CP/MAP/AP explained), seasonal rates note, weather/best time to visit.

## Restaurant / cafe / bakery / bar
| Page | URL | Must contain |
|---|---|---|
| Home | `/` | Hero (signature dish or interior), h1 "<Cuisine> restaurant in <locality>", Reserve + WhatsApp + Call, today's hours (open/closed now), signature dishes, menu teaser, ambience tile, reviews, location, order-online links |
| Menu | `/menu/` | HTML menu by category with sticky category chips, veg/non-veg markers, prices with tabular numbers, allergens/spice notes, "last updated" date, optional PDF download |
| Menu sub-pages (optional) | `/menu/breakfast/`, `/menu/drinks/` | For big menus or different service times |
| Reservations | `/reserve/` | Reservation method from BOOKING_SPEC (form, WhatsApp, platform widget), party size, date/time, policy (hold time, deposits for large groups) |
| Private dining / Events / Catering | `/events/` | Capacity, packages/menus, enquiry form |
| Gallery | `/gallery/` | Food, interior, events |
| Order online | link-out | Zomato/Swiggy/own ordering links in header/footer; don't rebuild ordering |
| Outlets (multi-branch) | `/locations/<branch>/` | One page per branch with its own NAP, hours, map and its own LocalBusiness JSON-LD; each links to its own GBP |

Cafe additions: coffee/bakery highlights, work-friendly info (Wi-Fi, power outlets, laptop hours), pet-friendly, live music schedule.

## About
Story, founders/chef, values, awards (only real, with year and source), press mentions, team photo.

## Contact
NAP from business.json, click-to-call, WhatsApp, email, hours table (with holiday note), map facade + Directions, enquiry form, parking/landmark directions, social links.

## Navigation
- Max 6 top-level links + one CTA pill. Hotels: Rooms, Dining, Experiences, Gallery, Offers, Contact + "Book now". Restaurants: Menu, Reserve, Events, Gallery, About, Contact + "Reserve a table".
- Mobile: hamburger + always-visible CTA in the bar + bottom action bar (WhatsApp / Call / Book).
- Footer repeats all pages + policies.

## URL and content rules
- Lowercase, hyphenated, no dates in URLs. Keep URLs stable after launch (changing them needs 301 redirects in `public/_redirects`).
- If the client had an old site, map old URLs to new ones with 301s (`public/_redirects` on Cloudflare) so they keep Google rankings.
- Every page: unique title + description, one h1, breadcrumbs on detail pages (BreadcrumbList JSON-LD optional).
