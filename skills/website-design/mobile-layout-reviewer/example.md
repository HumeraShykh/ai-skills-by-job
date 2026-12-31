# Example: Mobile Layout Reviewer

## Example input
Review our desktop pricing page for mobile: full-screen hero photo (700px tall) with text at the bottom, then a 4-column comparison table with 12 rows, a floating live-chat bubble at bottom-right, a sticky newsletter bar at the bottom, and 13px footnote text under the prices.

## Example output
### Top 3 Mobile Risks
- **Invisible call to action on load:** A 700px hero photo pushes the headline and pricing completely below the fold on a phone.
- **Unreadable 4-column table:** Four columns crammed into 375px force tiny text or awkward horizontal scrolling.
- **Blocked screen bottom:** Combining a sticky newsletter bar with a floating chat bubble covers buttons and content.

### Section-by-Section Fixes

| Area | Problem on Small Screens | Practical Fix |
| :--- | :--- | :--- |
| Hero image | 700px height fills the entire phone screen before showing value. | Reduce hero height on mobile to 240–300px or place the headline and CTA above the image. |
| 4-column pricing table | Text wraps into narrow, tall strips and columns lose alignment. | Stack each plan as a full-width card on mobile, with a toggle or accordion for the 12 feature rows. |
| Sticky newsletter bar + chat bubble | Two fixed elements overlap and eat 20–25% of the viewport. | Hide the sticky newsletter bar on mobile (keep signup in the footer) and delay the chat bubble until after scrolling. |
| 13px footnotes | Hard to read without pinching to zoom. | Raise body and footnote copy to at least 15–16px with generous line spacing (1.5). |

### Quick Phone Test Checklist
- Open the page on your own phone and check if the main headline and one button are visible without scrolling.
- Swipe left and right to confirm the page does not wobble horizontally.
- Tap every button with one thumb to verify nothing triggers the wrong link.
