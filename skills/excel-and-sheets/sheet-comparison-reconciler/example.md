# Example: Sheet Comparison Reconciler

## Example input
App: Google Sheets. Tab 'Invoices' has Invoice_ID in A2:A300 and Amount in B2:B300. Tab 'Bank_Export' has Reference_ID in A2:A300 and Deposit in B2:B300. Help me spot missing payments and amount differences.

## Example output
### Step 1: Check Invoices Against Bank_Export
Add three helper columns on the `Invoices` tab starting in row 2, then fill down:
- **Column C (`Bank_Deposit`):**
  ```excel
  =IFNA(XLOOKUP(A2, Bank_Export!$A$2:$A$300, Bank_Export!$B$2:$B$300), "Missing")
  ```
- **Column D (`Difference`):**
  ```excel
  =IF(C2="Missing", "", ROUND(B2 - C2, 2))
  ```
- **Column E (`Status`):**
  ```excel
  =IF(C2="Missing", "Not in Bank", IF(D2=0, "Matched", "Amount Mismatch"))
  ```

### Step 2: Check Bank_Export Against Invoices
On the `Bank_Export` tab in **Column C (`Invoice_Check`)**, enter in row 2 and fill down to catch deposits without a matching invoice:
```excel
=IF(COUNTIF(Invoices!$A$2:$A$300, A2)=0, "Extra in Bank", "Matched")
```

### Step 3: Reconciliation Summary Box
Place this small summary at the top of a `Summary` tab:

| Check | Formula |
| :--- | :--- |
| Matched Invoices | `=COUNTIF(Invoices!E2:E300, "Matched")` |
| Missing from Bank | `=COUNTIF(Invoices!E2:E300, "Not in Bank")` |
| Amount Mismatches | `=COUNTIF(Invoices!E2:E300, "Amount Mismatch")` |
| Extra Deposits in Bank | `=COUNTIF(Bank_Export!C2:C300, "Extra in Bank")` |

Filter `Invoices` Column E for `Not in Bank` and `Amount Mismatch` to investigate each item.
