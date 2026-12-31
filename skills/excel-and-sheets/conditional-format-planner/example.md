# Example: Conditional Format Planner

## Example input
App: Google Sheets. Task tracker range A2:F150. Column A is Task, Column D is Due Date, Column E is Status ('Open', 'In Progress', 'Done'). Highlight whole row: red if overdue and not Done, amber if due within 3 days and not Done, light gray if Done.

## Example output
### Rule Order & Formulas
Apply rules in this exact order so **Done** tasks never show as overdue:

| Priority | Condition | Apply to Range | Custom Formula | Suggested Fill & Text |
| :--- | :--- | :--- | :--- | :--- |
| 1 | Completed | `A2:F150` | `=AND($A2<>"", $E2="Done")` | Fill `#F3F4F6`, dark gray text `#6B7280` |
| 2 | Overdue | `A2:F150` | `=AND($A2<>"", $E2<>"Done", $D2<>"", $D2<TODAY())` | Fill `#FEE2E2`, dark red text `#991B1B` |
| 3 | Due in 3 days | `A2:F150` | `=AND($A2<>"", $E2<>"Done", $D2>=TODAY(), $D2<=TODAY()+3)` | Fill `#FEF3C7`, dark amber text `#92400E` |

### How to Apply in Google Sheets
1. Select `A2:F150`, then click **Format > Conditional formatting**.
2. Under **Format rules**, choose **Custom formula is** and paste Priority 1's formula.
3. Pick the soft fill and text color, click **Done**, then click **Add another rule** for Priorities 2 and 3.
4. Confirm Priority 1 sits at the top of the rules list (drag the handle on the left if needed).

### Readability Tip
The `$A2<>""` check ensures empty rows below your active tasks stay clean white instead of turning red.
