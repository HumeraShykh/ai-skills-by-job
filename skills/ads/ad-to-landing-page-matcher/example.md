# Example: Ad-to-Landing-Page Matcher

## Example input
Ad (Meta): "Spring Beginner Pottery Course: 6 weeks of hand-building basics. Early booking price £150 until 20 March. Book now."
Landing page: headline "Pottery Classes for Everyone", text about weekly drop-in sessions, price list showing £18 per session, button "See timetable". Navigation menu with shop and gift vouchers.

## Example output
### Match Summary
The ad promotes a 6-week beginner course with an early booking price, but the landing page focuses on drop-in sessions and a timetable. Visitors clicking the ad may not find the course or the offer they expected.

### Match Check

| Element | Ad | Landing Page | Match | Fix |
| :--- | :--- | :--- | :--- | :--- |
| Headline promise | Spring Beginner Pottery Course | Pottery Classes for Everyone | No | Change page headline to "Spring Beginner Pottery Course" |
| Offer | 6 weeks of hand-building basics | Weekly drop-in sessions | No | Add course details near the top of the page |
| Price | Early booking price £150 until 20 March | £18 per session | No | Show the course price and early booking deadline |
| Call to action | Book now | See timetable | Partial | Change button to "Book the course" |
| Distractions | None | Navigation with shop and gift vouchers | Partial | Reduce navigation on the course landing page |

### Priority Fixes
1. Change the landing page headline to match the course named in the ad.
2. Add the 6-week course details, price and early booking deadline near the top.
3. Change the main button to "Book the course" and link it to the course booking form.
4. Reduce competing links on the landing page.
