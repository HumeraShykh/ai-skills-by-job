# Example: Form Friction Reducer

## Example input
Purpose: kitchen remodeling quote request for a local contractor. Current required fields: First Name, Last Name, Email, Phone, Street Address, City, Zip Code, Project Budget, Square Footage, Preferred Start Date, How Did You Hear About Us, Detailed Project Description. Team only needs name, contact method, city/zip, and rough scope to schedule a call.

## Example output
### Field-by-Field Review

| Current Field | Decision | Reason |
| :--- | :--- | :--- |
| First Name + Last Name | Combine | One "Full Name" field cuts typing on phones. |
| Email | Keep (Required) | Needed to send call confirmation. |
| Phone | Make Optional | Some homeowners prefer email first; forcing a phone number causes drop-offs. |
| Street Address + City + Zip | Simplify | Ask only for "City or ZIP code" to confirm service area. |
| Project Budget | Make Optional | Dropdown ranges help, but many homeowners do not know costs yet. |
| Square Footage | Remove | Most people do not know their kitchen square footage offhand; measure on the visit. |
| Preferred Start Date | Simplify | Replace date picker with a quick dropdown (Next 3 months / 3–6 months / Just planning). |
| How Did You Hear About Us | Remove | Ask on the phone call instead of slowing down the form. |
| Detailed Project Description | Keep (Required) | Short 2-line prompt helps the contractor prepare. |

### Streamlined Form Layout
1. **Full Name** (required)
2. **Email Address** (required)
3. **City or ZIP Code** (required) — *Helper: So we can confirm we serve your area.*
4. **What would you like to update?** (required, short text box) — *Helper: Example: new cabinets, countertops, or full layout change.*
5. **Rough Timeline** (optional dropdown: Within 3 months / 3–6 months / Just exploring)
6. **Phone Number** (optional) — *Helper: Add if you prefer a quick call or text.*

### Button & Reassurance Line
- **Button:** Request My Free Estimate Call
- **Reassurance:** We reply within one business day. We never share your contact details.
