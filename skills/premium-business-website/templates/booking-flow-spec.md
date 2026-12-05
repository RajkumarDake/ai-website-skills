# BOOKING_SPEC

The single description of how a visitor becomes a booking/reservation/enquiry on this site. Agents build CTAs, forms and tracking from this file. See references/booking-and-enquiries.md.

## 1. Primary action
- Primary CTA label (e.g. "Book now", "Reserve a table", "Enquire"):
- Path: [ ] WhatsApp  [ ] Call  [ ] Enquiry form  [ ] Booking engine deep link  [ ] Reservation platform widget/link  [ ] Order-online links
- Secondary actions (order on mobile bottom bar, max 3): 1. ____ 2. ____ 3. ____

## 2. WhatsApp
- Number (E.164, digits only for wa.me): 
- Default message: "Hi <Business>, I found you on your website. "
- Per-page messages:
  - Room page: "Hi, I'd like to book the {room} for {dates}, {guests} guests."
  - Reserve page: "Hi, I'd like a table for {party} on {date} at {time}."
  - Events page: "Hi, I'm planning a {event type} for about {guests} guests on {date}."
- Reply hours promised on the site:

## 3. Call
- Number (display / tel:):
- Call hours:

## 4. Enquiry / reservation form
- Fields: name*, phone*, email, {check-in*, check-out*, adults*, children, room type} | {date*, time*, party size*, occasion}, message, consent*
- Backend: [ ] Cloudflare Worker + Turnstile + send_email  [ ] form service (name: ____)  [ ] other: ____
- Deliver to (emails): 
- Also notify via (Telegram/WhatsApp/none):
- Success message text:
- Auto-reply to guest (yes/no, text):
- Rate limit / spam rules:

## 5. Booking engine / reservation platform (if any)
- Provider:
- Property/venue ID:
- Base URL:
- Supported params (check-in, check-out, adults, children, room code, promo, currency, language):
- Example tested URL:
- Room code mapping: | Site room slug | Engine room code |
- Open in: same tab / new tab
- UTM: utm_source=website&utm_medium=referral&utm_campaign=book_button

## 6. Payments (if any)
- Method: payment link / UPI QR / pay at property
- When requested (after confirmation, deposit %):
- Policy pages required by gateway done? (Contact, Terms, Privacy, Refund/Cancellation)

## 7. Tracking (GA4 events)
| Event | Trigger | Params | Key event? |
|---|---|---|---|
| whatsapp_click | any wa.me link | page_location, item_name | yes |
| call_click | any tel: link | page_location | yes |
| form_submit | form success | form_name | yes |
| begin_booking | engine deep link opened | item_name, check_in, nights | yes |
| directions_click | maps/directions link | page_location | no |
| menu_view | menu page/PDF | menu_section | no |

## 8. Acceptance tests (owner signs off)
- [ ] WhatsApp opens with the right text (Android + iPhone)
- [ ] Call dials
- [ ] Form: success, validation, spam blocked, email received < 1 min
- [ ] Booking link: right property, dates, guests, currency
- [ ] GA4 DebugView shows the events
