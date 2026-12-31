# Example: Market Sizing Estimator

## Example input
Business: dog grooming van serving a town. Price: £45 per groom, average every 8 weeks.
Data: town has 20,000 households. Assumption: 25% to 30% of households own a dog. Assumption: 20% to 35% of dog owners would use a mobile groomer.
Capacity: van can do 6 grooms a day, 5 days a week.

## Example output
### Customer Definition
Dog-owning households in the town that would use a mobile groomer, with grooming needed about every eight weeks.

### Calculation

| Step | Low | High | Basis |
| :--- | :--- | :--- | :--- |
| Households in town | 20,000 | 20,000 | Supplied data |
| Dog-owning households | 5,000 | 6,000 | Assumption: 25% to 30% |
| Would use a mobile groomer | 1,000 | 2,100 | Assumption: 20% to 35% of dog owners |

### Reachable Customers
Capacity is 6 grooms a day, 5 days a week, so 30 grooms a week. If each dog is groomed every 8 weeks, the van can serve about 240 regular dogs. This is well below the estimated 1,000 to 2,100 potential customers, so capacity, not market size, limits reach.

### Revenue Range
At £45 per groom and about 6.5 grooms per dog per year, 240 regular dogs would mean about 1,560 grooms a year, or roughly £70,200 if fully booked. Actual bookings will depend on demand and scheduling.

### Assumptions to Check
- Share of households owning a dog, ideally from a local or national survey.
- Share of dog owners open to mobile grooming, which could be tested with a small local survey.
- Whether customers book every 8 weeks on average.
- Travel time between appointments, which may reduce daily capacity.
