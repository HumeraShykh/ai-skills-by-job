# Example: Internal Link Planner

## Example input
Site: a home baking blog. Pages: 1. Beginner's Guide to Sourdough Bread (main guide); 2. How to Make a Sourdough Starter; 3. Why Is My Sourdough Flat?; 4. Best Flour for Bread Baking;
5. Easy Cinnamon Rolls; 6. Sourdough Discard Pancakes; 7. About the Baker.
Notes: the starter guide links to the main guide with "click here". The flat sourdough article has no links to it. Discard pancakes has no internal links.

## Example output
### Link Review
The sourdough pages form a clear topic group but are weakly connected, and the flat sourdough article and discard pancakes page receive no internal links. The starter guide also uses vague anchor text.

### Suggested Links

| Priority | Source Page | Target Page | Anchor Text | Placement |
| :--- | :--- | :--- | :--- | :--- |
| High | How to Make a Sourdough Starter | Beginner's Guide to Sourdough Bread | beginner sourdough bread guide | Replace "click here" in the section on using the starter |
| High | Beginner's Guide to Sourdough Bread | How to Make a Sourdough Starter | make your own sourdough starter | In the ingredients section, before the recipe |
| High | Beginner's Guide to Sourdough Bread | Why Is My Sourdough Flat? | why sourdough turns out flat | In the troubleshooting or baking section |
| Medium | Why Is My Sourdough Flat? | How to Make a Sourdough Starter | check your sourdough starter | Where starter strength is discussed |
| Medium | Beginner's Guide to Sourdough Bread | Best Flour for Bread Baking | choosing flour for bread | In the ingredients section |
| Medium | Sourdough Discard Pancakes | How to Make a Sourdough Starter | sourdough starter guide | In the introduction, for readers new to starters |
| Low | How to Make a Sourdough Starter | Sourdough Discard Pancakes | sourdough discard pancakes | Where leftover discard is mentioned |
| Low | Easy Cinnamon Rolls | Best Flour for Bread Baking | best flour for bread baking | In the ingredients section |

### Orphan or Underlinked Pages
- Why Is My Sourdough Flat?: no internal links point to it.
- Sourdough Discard Pancakes: no internal links point to it.
- About the Baker: link from the site menu or author box if not already linked.
