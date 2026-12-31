# Example: Market Sizing Estimator

## Example input
Service: mobile bicycle tune-up van ($85 average tune-up, 1x per year) serving one mid-sized city. Known facts: city has ~90,000 households; I work solo 4 days/week and can complete at most 6 tune-ups per day (max ~24/week across a 30-week cycling season).

## Example output
### Customer Unit & Pricing
- **Unit:** Local cycling households paying for an annual mobile tune-up.
- **Average Ticket:** $85 per visit (once per year).

### Bottom-Up Math

| Step | Figure | Source / Status |
| :--- | :--- | :--- |
| Total households in service city | 90,000 | `[Provided]` |
| Households owning at least 1 adult bike (~35%) | 31,500 | `[Assumption — Verify]` |
| Willing to pay for convenience tune-up (~15% of bike households) | 4,725 | `[Assumption — Verify]` |
| **Addressable local customer pool** | **~4,725 households/year** | Calculated (`4,725 × $85 = ~$401,625/yr` total pool) |
| **Solo operational ceiling** (24 bikes/wk × 30 wks) | **720 tune-ups/year** | `[Provided]` capacity limit (`$61,200/yr` max at full booking) |

### Sensitivity Check (Solo First-Year Scenarios)
Because solo capacity (720/year) is much smaller than the estimated local pool, demand is less likely to be the ceiling than local awareness and booking consistency:

| Scenario | Bookings / Week (30 wks) | Annual Jobs | Gross Revenue Estimate |
| :--- | :--- | :--- | :--- |
| Conservative | 6 / week | 180 | $15,300 |
| Base | 12 / week | 360 | $30,600 |
| Busy | 18 / week | 540 | $45,900 |

### What to Verify Next
- Check local bike-club counts, municipal cycling surveys, and how many existing bike shops have 2+ week repair waitlists in spring.
- Test real willingness to pay $85 by offering 15 neighborhood pilot slots before investing in van build-out.
