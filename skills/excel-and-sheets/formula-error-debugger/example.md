# Example: Formula Error Debugger

## Example input
App: Excel.
Formula in D2: =VLOOKUP(A2, Prices!A2:B50, 2, FALSE).
Row 2 works, row 15 shows #N/A even though SKU 1045 exists on Prices!A20.

## Example output
### Likely Cause
The lookup range `Prices!A2:B50` has no $ signs, so when the formula was copied down to row 15 it shifted to `Prices!A15:B63` and skipped SKUs stored above row 15. A second possibility is that SKU 1045 is stored as text on one sheet and as a number on the other, which VLOOKUP treats as different values.

### Fixed Formula
Paste into D2 and copy down:
```
=IFNA(VLOOKUP(A2, Prices!$A$2:$B$50, 2, FALSE), "SKU not found")
```
If one SKU column is text and the other is numbers, convert both to the same type, or use `=VALUE(A2)` inside the lookup when the lookup column holds numbers.

### Confirm the Cause
- Click D15 and check the formula bar: if it shows `Prices!A15:B63`, the missing $ signs caused the error.
- In an empty cell, enter `=A15=Prices!A20`. If it returns FALSE although both show 1045, check the data types or trailing spaces with `=LEN(A15)`.

### Prevention
Convert the Prices range into an Excel table (Ctrl+T) so references stay fixed and expand when new SKUs are added.
