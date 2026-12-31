# Example: Formula Error Debugger

## Example input
App: Excel. Formula in D2: =VLOOKUP(A2, Prices!A2:B50, 2, FALSE). Row 2 works, row 15 shows #N/A even though SKU '1045' exists on Prices!A20.

## Example output
### Why It Broke
Two things are likely happening here. First, your lookup range `Prices!A2:B50` has no `$` signs, so when you dragged the formula down to row 15, Excel shifted the range to `Prices!A15:B63`, skipping any SKU stored above row 15. Second, if SKU `1045` is stored as text on one sheet and as a number on the other, `VLOOKUP` treats them as different values.

### Fixed Formula
Paste this into `D2` and drag it down again:
```excel
=IFNA(VLOOKUP(A2, Prices!$A$2:$B$50, 2, FALSE), "SKU Not Found")
```
If `A2` is text and `Prices!A` is numbers (or vice versa), normalize both sides or use `XLOOKUP` after matching their format.

### Quick Diagnostic Check
- Click cell `D15` and look at the formula bar: if it says `Prices!A15:B63`, the missing `$` signs caused the error.
- Test `=A15=Prices!A20` in an empty cell. If it returns `FALSE` even though both look like `1045`, check for trailing spaces (`=LEN(A15)`) or convert both columns to the same format (Text or Number).

### Prevention Tip
Convert your `Prices` lookup range into a named Excel Table (`Ctrl+T`) so references stay locked and grow automatically when you add new SKUs.
