# Example: Accessibility Copy Checker

## Example input
Homepage draft for Brightleaf Tutoring, a maths and English tutoring service for ages 8 to 16.
HTML notes: H1 "Welcome", then an H4 "Our subjects". Three cards each end with a "Read more" link (Maths, English, Exam Prep).
Hero image: a tutor helping two students at a table, alt text "image1.jpg". A decorative leaf divider has alt "leaf graphic".
Contact form: email field has only placeholder text "Email"; required fields are marked only with a red border.

## Example output
### Summary
The draft is readable but has several issues that block screen-reader and keyboard users: the heading order skips a level, three identical "Read more" links lead to different pages, and the email field has no visible label. Fixing the form and the links should come first.

### Heading Outline
- Current: H1 "Welcome" > H4 "Our subjects"
- Corrected: H1 "Brightleaf Tutoring" (more descriptive than "Welcome") > H2 "Our subjects"

### Issues and Rewrites

| Element | Current Copy | Issue | Suggested Rewrite | Impact |
| :--- | :--- | :--- | :--- | :--- |
| Email field | Placeholder "Email" only | Placeholder disappears while typing and is not a reliable label | Add a visible label "Email address" above the field | High |
| Required fields | Red border only | Meaning is carried by color alone | Add "(required)" to each required label | High |
| Card links (x3) | Read more | Same label, three destinations | "About maths tutoring", "About English tutoring", "About exam prep" | High |
| H1 | Welcome | Does not say what the page is | Brightleaf Tutoring | Medium |
| H4 | Our subjects | Skips H2 and H3 | Change to H2, keep the wording | Medium |

### Image Alt Text

| Image | Type | Recommended Alt Text |
| :--- | :--- | :--- |
| Tutor helping two students at a table | Informative | A tutor working through a maths problem with two students |
| Leaf divider | Decorative | "" (empty alt) |
