# Example: Abandoned Cart Email Series

## Example input
Store: Meadow & Loom (handmade merino wool throws and cushions). Shipping: free US shipping on orders over $75, ships in 2 business days. Returns: easy 30-day returns. Support: hello@meadowandloom.example. Optional incentive for Email 2: none—prefer highlighting 30-day returns and personal color-matching help.

## Example output
### Email 1: Helpful Reminder (3 Hours Later)
**Subject Options:**
- `Still thinking it over? Your Meadow & Loom cart is saved`
- `Left something behind at Meadow & Loom`

**Body:**  
Hi [First Name],

Life gets busy—we saved the items in your Meadow & Loom cart so you do not have to hunt for them again:

*[Dynamic Cart Product Block]*

If you have any questions about wool weight, measurements, or how a shade looks in natural light, just hit reply and we will happily help.

**Button:** Return to Your Cart

### Email 2: Reassurance & Final Nudge (28 Hours Later)
**Subject Options:**
- `Questions about sizing or colors? Happy to help`
- `A quick note on shipping & 30-day returns`

**Body:**  
Hi [First Name],

Picking textiles online can feel tricky when you cannot touch the fabric first. Just in case you are still deciding on the items in your cart, here is what to expect with every order:
- **Ships fast:** Leaves our studio within 2 business days (free US shipping over $75).
- **Zero stress returns:** Try it in your room—easy 30-day returns if the color or feel is not quite right.

Reply to `hello@meadowandloom.example` anytime if you want a daylight swatch photo.

**Button:** View My Saved Cart

### Automation Guardrail
Configure your store flow to cancel Email 2 automatically the moment a shopper completes their purchase, and cap this sequence at 2 emails so you never crowd a customer's inbox.
