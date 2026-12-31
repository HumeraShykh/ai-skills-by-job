# Example: SOP Procedure Writer

## Example input
Task: Weekly Friday Shop Inventory Low-Stock Check for a small bakery supply store. Owner: Assistant Manager. Trigger: Every Friday at 2:00 PM. Tools: Square POS dashboard, Google Sheet 'Reorder_Log', supplier email list. Rough steps: export low-stock report (items under 10 units), compare against open orders in Reorder_Log so we do not double-order, add any genuinely low items to the sheet with supplier name and qty needed, send supplier order emails before 4:00 PM Friday cutoff, mark status 'Ordered'. If a top-5 bestseller is out of stock completely, text the owner immediately.

## Example output
### SOP Metadata

| Field | Details |
| :--- | :--- |
| **Owner** | Assistant Manager |
| **Trigger** | Every Friday at 2:00 PM |
| **Estimated Time** | 25 to 35 minutes |
| **Tools Needed** | Square POS Dashboard, `Reorder_Log` Google Sheet, Supplier Email Directory |
| **Review Cadence** | Quarterly |

### Step-by-Step Procedure
1. Open the Square POS Dashboard and run the **Low-Stock Report** filtered for items with fewer than **10 units** on hand.
2. Export or open the report alongside the `Reorder_Log` Google Sheet.
3. Check every item on the Low-Stock Report against rows marked `Ordered` in `Reorder_Log` so you do not place duplicate orders.
4. For each genuinely low item not yet on order, add a new row to `Reorder_Log` with today's date, SKU, current stock count, supplier name, and standard reorder quantity.
5. Draft and send purchase order emails to each listed supplier **before the 4:00 PM Friday cutoff** so shipments leave Monday.
6. Update the Status column in `Reorder_Log` from `Pending` to `Ordered` and paste the supplier confirmation number when it arrives.

### Definition of Done
- [ ] Every item under 10 units is accounted for in `Reorder_Log`.
- [ ] All required supplier emails were sent before 4:00 PM Friday.
- [ ] No duplicate orders were placed for items already in transit.

### Escalation Rule
If any top-5 bestselling SKU hits **0 units** on hand—or if a supplier replies that an item is backordered past 7 days—text the store owner immediately rather than waiting for Monday.
