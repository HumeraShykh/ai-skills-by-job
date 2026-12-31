# Example: Navigation Menu Architect

## Example input
Site: Oak & Ivy Dental Practice. Current top menu (10 items): Home, About Us, Our Team, Meet the Dentists, Treatments,
Cosmetic, Implants, Hygienist, Fees, New Patients, Contact, Blog, Careers.
Main audiences: new patients looking for a dentist, existing patients checking fees or booking. Primary action: book an appointment.
Careers gets few visits. Cosmetic and Implants are treatment pages.

## Example output
### Navigation Summary
The menu is reduced from thirteen links to six top-level items grouped by what patients come to do. Treatment pages sit under Treatments, and supporting pages move to the footer.

### Top Menu
1. Treatments
   - General dentistry
   - Cosmetic dentistry
   - Implants
   - Hygienist visits
2. Fees
3. New Patients
4. About
   - Our practice
   - Our team
5. Contact
6. **Book an appointment** (button)

### Mobile Menu
- Same order as desktop, opened from a menu button.
- Treatments and About expand to show their pages.
- "Book an appointment" stays visible in the header next to the menu button.
- Phone number shown at the bottom of the open menu.

### Footer Links
- Practice: About, Our team, Blog, Careers
- Patients: New Patients, Fees, Treatments
- Contact: address, phone, opening hours
- Policies: privacy, complaints procedure [confirm policy pages]

### Page Changes

| Page | Change | Reason |
| :--- | :--- | :--- |
| Meet the Dentists | Merge | Overlaps with Our Team |
| About Us | Rename | "Our practice" sits clearly under About |
| Cosmetic, Implants, Hygienist | Move | Grouped under the Treatments dropdown |
| Blog | Move | Useful but not a main task; linked from the footer |
| Careers | Move | Few visits; linked from the footer |
