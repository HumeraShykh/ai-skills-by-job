# Example: Internal Link Planner

## Example input
Priority pages: /services/dog-walking and /services/puppy-visits. Existing pages:
- /services/dog-walking
- /services/puppy-visits
- /blog/how-much-exercise-does-a-puppy-need
- /blog/walking-dogs-in-hot-weather
- /blog/first-week-with-a-new-puppy
- /blog/best-harnesses-for-pullers
- /faq
- /about

## Example output
### Recommended Internal Links

| Source Page | Link To (Target) | Suggested Anchor Text | Placement Note |
| :--- | :--- | :--- | :--- |
| `/blog/first-week-with-a-new-puppy` | `/services/puppy-visits` | `midday puppy drop-in visits` | In the section on workday potty schedules. |
| `/blog/how-much-exercise-does-a-puppy-need` | `/services/puppy-visits` | `age-appropriate puppy visits` | Near the end when discussing short, frequent outings. |
| `/blog/how-much-exercise-does-a-puppy-need` | `/blog/first-week-with-a-new-puppy` | `first-week puppy routine` | In the opening paragraph for new owners. |
| `/blog/walking-dogs-in-hot-weather` | `/services/dog-walking` | `shaded local dog walks` | In the summer safety wrap-up section. |
| `/blog/best-harnesses-for-pullers` | `/services/dog-walking` | `solo and small-group dog walking` | In the section on safe leash handling. |
| `/services/dog-walking` | `/blog/walking-dogs-in-hot-weather` | `our hot-weather walking checklist` | Inside the safety standards note on the service page. |
| `/services/puppy-visits` | `/faq` | `common booking and key-access questions` | Right above the booking button to ease doubts. |
| `/about` | `/services/dog-walking` | `daily dog walking services` | In the team intro paragraph. |

### Priority Page Check
- `/services/dog-walking` now receives contextual links from two relevant care guides plus `/about` using varied, natural anchor text.
- `/services/puppy-visits` is directly supported by both puppy blog posts and links smoothly to `/faq` to answer logistics questions.
