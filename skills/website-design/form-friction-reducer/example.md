# Example: Form Friction Reducer

## Example input
Form: "Get a quote" on the site of Marlow Plumbing, a two-person plumbing business.
Current fields, all required: First name, Last name, Email, Phone, Company name, Full address, Postcode, Type of job (dropdown with 14 options),
Preferred date, How did you hear about us?, Message.
Most visitors use phones. The team replies by phone or email and books a visit after a short call.

## Example output
### Form Goal
The form only needs enough detail for Marlow Plumbing to call or email back and understand the job before booking a visit. Address details and lead source can wait until that call.

### Field Decisions

| Field | Decision | Reason |
| :--- | :--- | :--- |
| First name, Last name | Merge | One "Your name" field is enough to reply |
| Email | Keep | Needed to reply in writing |
| Phone | Optional | Useful for a quick call, but email is enough to respond |
| Company name | Remove | Not needed for household plumbing quotes |
| Full address | Later | Collected during the follow-up call |
| Postcode | Keep | Shows whether the job is in the service area |
| Type of job | Keep | Helps prepare, but shorten to 6 options plus "Other" |
| Preferred date | Optional | Helpful but not needed to reply |
| How did you hear about us? | Remove | Marketing detail, not needed for the quote |
| Message | Keep | Lets people describe the problem in their own words |

### Revised Field List
1. Your name (text, required)
2. Email (email, required)
3. Phone (tel, optional)
4. Postcode (text, required)
5. Type of job (dropdown: Leak, Blocked drain, Boiler or heating, Bathroom fitting, Tap or toilet repair, Other; required)
6. Preferred date (date, optional)
7. Describe the problem (textarea, required)

### Labels, Errors and Button
- Label: "Postcode" with helper text "So we can check you are in our service area."
- Error: "Enter your email address so we can reply, for example name@example.com."
- Error: "Choose the type of job, or pick Other and describe it below."
- Error: "Add a short description of the problem."
- Button: "Request a quote", followed by "We reply by email or phone to arrange a visit."
