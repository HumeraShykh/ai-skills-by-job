# Example: Schema Markup Generator

## Example input
Page: event page for "Beginner Pottery Workshop" at Clay Corner Studio, 8 Market Street, Leeds.
Date: Saturday 9 May 2026, 10:00 to 13:00. Price: £45. URL: https://example.com/events/beginner-pottery-workshop.
Organiser: Clay Corner Studio. Description on page: A three-hour workshop for beginners covering hand-building basics.

## Example output
### Schema Type
Event, because the page describes a scheduled workshop with a date, time, location and price.

### JSON-LD
```
{
  "@context": "https://schema.org",
  "@type": "Event",
  "name": "Beginner Pottery Workshop",
  "description": "A three-hour workshop for beginners covering hand-building basics.",
  "startDate": "2026-05-09T10:00:00",
  "endDate": "2026-05-09T13:00:00",
  "eventAttendanceMode": "https://schema.org/OfflineEventAttendanceMode",
  "eventStatus": "https://schema.org/EventScheduled",
  "location": {
    "@type": "Place",
    "name": "Clay Corner Studio",
    "address": {
      "@type": "PostalAddress",
      "streetAddress": "8 Market Street",
      "addressLocality": "Leeds"
    }
  },
  "offers": {
    "@type": "Offer",
    "price": "45",
    "priceCurrency": "GBP",
    "url": "https://example.com/events/beginner-pottery-workshop"
  },
  "organizer": {
    "@type": "Organization",
    "name": "Clay Corner Studio"
  },
  "url": "https://example.com/events/beginner-pottery-workshop"
}
```

### Testing Steps
- Paste the code into a structured data testing tool and fix any errors or warnings.
- Check that the date, price and location match the visible page.
- After publishing, review structured data reports in search console.

### Missing Details
- Postcode for the studio address.
- Time zone, if the site wants to include it in the dates.
- Availability and booking URL, if shown on the page.
