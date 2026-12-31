# Example: Formula Builder and Explainer

## Example input
App: Google Sheets. Tab 'Sales' has Date in A2:A500, Region in B2:B500, Status in C2:C500, and Amount in D2:D500. In a summary tab, cell A2 has 'North'. Give me a formula to sum Amount where Region matches A2 and Status is 'Paid'.

## Example output
### Copy-Paste Formula
```excel
=SUMIFS(Sales!$D$2:$D$500, Sales!$B$2:$B$500, A2, Sales!$C$2:$C$500, "Paid")
```

### How It Works
1. `SUMIFS(...)` adds numbers only when every listed condition is true.
2. `Sales!$D$2:$D$500` is the range of amounts to add up. The `$` signs lock the rows so you can drag the formula down for other regions.
3. `Sales!$B$2:$B$500, A2` checks that the Region column matches whatever region name sits in cell `A2` (for example, `North`).
4. `Sales!$C$2:$C$500, "Paid"` checks that the Status column equals `Paid` (text matches are case-insensitive in Google Sheets).

### Compatibility Note
This exact formula works identically in both Google Sheets and all modern versions of Microsoft Excel. If your sales table grows past row 500, replace `500` with `5000` or use whole-column ranges like `Sales!$D:$D`.

### Quick Test
If row 2 is `North | Paid | 400`, row 3 is `North | Pending | 250`, and row 4 is `South | Paid | 300`, the formula returns `400`. Watch out for extra spaces like `"Paid "` in Status cells, which will prevent a match.
