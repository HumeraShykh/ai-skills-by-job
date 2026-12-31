# Example: Mobile Layout Reviewer

## Example input
Page: mobile homepage of Harbour Yoga Studio, viewed at 375 px wide.
Notes: a full-screen photo slider takes the whole first screen; the "Book a class" button sits below it.
Top menu shows 7 links in one row, text about 11 px, links touching each other. Class timetable is a wide table that runs off the right edge.
A newsletter popup opens on load and covers most of the screen. Body text is 14 px.

## Example output
### Mobile Summary
On phones, the first screen shows only the photo slider, so visitors must scroll to find the booking button, and a popup covers the page on load. The menu is hard to tap and the timetable overflows sideways; fixing these should make booking easier to reach.

### Issues and Fixes

| Priority | Area | Problem | Recommended Fix |
| :--- | :--- | :--- | :--- |
| High | Popup | Newsletter popup covers most of the screen on load | Show it after a delay or on exit intent, or replace it with an inline signup near the footer |
| High | First screen | Full-screen slider pushes "Book a class" below the fold | Replace the slider with one image at about half screen height, with the heading and booking button visible |
| High | Navigation | 7 links in one row at about 11 px, touching each other | Use a menu button that opens a vertical list with large, spaced links |
| Medium | Timetable | Wide table runs off the right edge | Show each day as a stacked card on phones, or allow horizontal scrolling with a visible cue |
| Medium | Body text | 14 px body text is small for comfortable reading | Increase body text to about 16 px with line height around 1.5 |

### Quick Wins
- Delay or remove the newsletter popup on mobile.
- Swap the slider for a single image and move the booking button into the first screen.
- Increase body text size in the theme settings.

### Needs a Developer
- Build a stacked card version of the timetable for narrow screens, if the theme has no responsive table option.
- Adjust the mobile menu if the theme cannot switch to a menu button.
