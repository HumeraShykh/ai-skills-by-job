# Example: Customer Review Miner

## Example input
Product: our insulated lunch bag. 12 pasted reviews (sample):
1 (5 stars) Keeps food cold until lunch, love the size. / 2 (2 stars) Zip broke after a month. / 3 (4 stars) Good size but the strap is uncomfortable. / 4 (5 stars) Perfect for work, easy to clean.
5 (1 star) Zip stuck on day one. / 6 (4 stars) Keeps things cool, wish it had a pocket inside. / 7 (3 stars) Strap digs into shoulder. / 8 (5 stars) Great size for meal prep containers.
9 (2 stars) Lining stained easily. / 10 (4 stars) Nice design, zip feels flimsy. / 11 (5 stars) Easy to clean and fits my containers. / 12 (3 stars) Delivery was late but bag is fine.

## Example output
### Overview
All 12 reviews were analysed and none were removed. The most common praise is size and ease of cleaning, while the most common complaints concern the zip and the shoulder strap.

### Themes

| Theme | Praise Count | Complaint Count | Representative Quote |
| :--- | :--- | :--- | :--- |
| Size and fit | 3 | 0 | "Great size for meal prep containers." |
| Keeps food cold | 2 | 0 | "Keeps food cold until lunch, love the size." |
| Cleaning | 2 | 1 | "easy to clean" / "Lining stained easily." |
| Zip quality | 0 | 3 | "Zip broke after a month." |
| Shoulder strap | 0 | 2 | "Strap digs into shoulder." |
| Inside pocket | 0 | 1 | "wish it had a pocket inside." |
| Delivery | 0 | 1 | "Delivery was late but bag is fine." |

### Customer Language
- "easy to clean"
- "fits my containers"
- "zip feels flimsy"
- "strap is uncomfortable"

### Implications
- Review zip quality with the supplier, as three reviews mention zip problems.
- Consider strap comfort, mentioned in two reviews.
- Highlight size for meal prep containers and ease of cleaning in product copy.
- An inside pocket was requested once and could be considered for future versions.

### Limits
- Twelve reviews is a small sample and may not reflect all customers.
- Reviews do not show when bags were bought, so product changes cannot be compared.
