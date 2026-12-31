# Example: Conditional Format Planner

## Example input
App: Google Sheets. Sheet "Tasks", range A2:F200. Columns: A Task, B Owner, C Due date, D Status (Not started, In progress, Done), E Priority, F Notes.
Want: overdue tasks in light red, tasks due within 3 days in light amber, completed tasks greyed out. Empty rows should stay unformatted.

## Example output
### Formatting Goal
Make overdue and soon-due tasks easy to spot on the Tasks sheet, while completed tasks fade into the background and empty rows stay clean.

### Rules

| Order | Applies To | Condition | Rule Type or Formula | Format |
| :--- | :--- | :--- | :--- | :--- |
| 1 | A2:F200 | Status is Done | Custom formula: `=$D2="Done"` | Grey text #6B6B6B, no fill |
| 2 | A2:F200 | Due date before today, not done, due date not blank | Custom formula: `=AND($C2<>"", $C2<TODAY(), $D2<>"Done")` | Light red fill #F4CCCC |
| 3 | A2:F200 | Due within the next 3 days, not done | Custom formula: `=AND($C2<>"", $C2>=TODAY(), $C2<=TODAY()+3, $D2<>"Done")` | Light amber fill #FCE5CD |

### Setup Steps
1. Select A2:F200, then open Format > Conditional formatting.
2. Add rule 1 with "Custom formula is" and enter `=$D2="Done"`. Set grey text.
3. Add rule 2 with `=AND($C2<>"", $C2<TODAY(), $D2<>"Done")` and a light red fill.
4. Add rule 3 with `=AND($C2<>"", $C2>=TODAY(), $C2<=TODAY()+3, $D2<>"Done")` and a light amber fill.
5. Drag rule 1 to the top so completed tasks are grey even if their due date has passed.

### Test Rows
- Due yesterday, status In progress: light red.
- Due tomorrow, status Not started: light amber.
- Due last week, status Done: grey text, no red fill.
- Empty row: no formatting.
