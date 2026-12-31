# Example: Messy Table Cleaner

## Example input
App: Excel. Columns: A=Full Name ('  SARA khan '), B=Email ('Sara.Khan@Example.COM '), C=Signup Date ('2026-03-04' and '03/05/2026'), D=City ('austin'). Need clean names, lowercase emails, YYYY-MM-DD dates, and duplicate email flags.

## Example output
### Issues Spotted
- Leading and trailing spaces in Full Name and Email.
- Mixed uppercase and lowercase letters in Name, Email, and City.
- Dates stored in two different formats (ISO text and US slash format).
- Potential duplicate signups sharing the same email address.

### Column Cleanup Formulas
Keep your original export on `Raw_Data` and place these formulas in row 2 of a new `Clean_Data` tab, then fill down:

| Column | Problem | Helper Formula | Result Example |
| :--- | :--- | :--- | :--- |
| A (Full Name) | Extra spaces & mixed case | `=PROPER(TRIM(CLEAN(Raw_Data!A2)))` | `Sara Khan` |
| B (Email) | Spaces & uppercase letters | `=LOWER(TRIM(Raw_Data!B2))` | `sara.khan@example.com` |
| C (Signup Date) | Mixed date formats | `=IF(ISNUMBER(Raw_Data!C2), Raw_Data!C2, DATEVALUE(TRIM(Raw_Data!C2)))` (format column as `yyyy-mm-dd`) | `2026-03-04` |
| D (City) | Lowercase text | `=PROPER(TRIM(Raw_Data!D2))` | `Austin` |

### Safe Duplicate Check
In column E (`Duplicate_Flag`) on `Clean_Data`, enter:
`=IF(COUNTIF($B$2:B2, B2)>1, "Duplicate", "Keep")`
1. Filter column E for `Duplicate` to review repeat rows before removing them.
2. Once verified, copy `Clean_Data` and use **Paste Special > Values** so the cleaned table no longer depends on `Raw_Data`.
