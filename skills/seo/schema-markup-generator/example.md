# Example: Schema Markup Generator

## Example input
Type: LocalBusiness (Bakery). Name: Sunnyside Bakehouse. URL: https://sunnysidebakehouse.example. Phone: +1-512-555-0194. Address: 412 Elm Ave, Austin, TX 78704, US. Hours: Wednesday–Sunday 7:00 AM to 2:00 PM. Price range: $.

## Example output
### Copy-Paste JSON-LD
Paste this inside the `<head>` of your homepage (or via your CMS custom code header box):
```html
<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Bakery",
  "name": "Sunnyside Bakehouse",
  "url": "https://sunnysidebakehouse.example",
  "telephone": "+1-512-555-0194",
  "priceRange": "$",
  "address": {
    "@type": "PostalAddress",
    "streetAddress": "412 Elm Ave",
    "addressLocality": "Austin",
    "addressRegion": "TX",
    "postalCode": "78704",
    "addressCountry": "US"
  },
  "openingHoursSpecification": [
    {
      "@type": "OpeningHoursSpecification",
      "dayOfWeek": [
        "Wednesday",
        "Thursday",
        "Friday",
        "Saturday",
        "Sunday"
      ],
      "opens": "07:00",
      "closes": "14:00"
    }
  ]
}
</script>
```

### Fields to Double-Check
- Add an `"image": "https://..."` line pointing to your real storefront or logo URL once live.
- Confirm your displayed website hours and address match this JSON-LD word for word.

### How to Validate
1. Copy the snippet above and paste it into the Schema Markup Validator (`validator.schema.org`) or Google's Rich Results Test.
2. Confirm zero syntax errors or missing required property warnings appear before publishing to your live site.
3. After publishing, re-test the live page URL once to verify your CMS did not strip quotation marks or escape characters.
