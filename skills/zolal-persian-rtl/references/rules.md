# Rules

Cite rules by code, for example C3 or W5. Fix groups in this order: C, W, L, I, B. Persian and RTL rules are P1 to P18 in `rtl-fa.md`.

An exception applies only if you can say which one and why.

## C. Clutter

Things that take space and give nothing back.

| Code | Tell | Fix | How to check | Leave it when |
|---|---|---|---|---|
| C1 | Gradients, glows, colored shadows, gradient text | One flat color | Search styles for gradient and zero-offset shadows | A fade that shows more content to scroll |
| C2 | Emoji in place of icons | One icon set, one size, one stroke | Search for emoji in markup and strings | A person typed it |
| C3 | Colored stripe on the start edge of rows and cards | Remove it, separate with space | Look for thick one-sided borders | The color is a key, an alert, or the one selected row |
| C4 | Small pill or label above the heading | Delete it | Read the line above each heading | Breadcrumbs |
| C5 | Badge on every row | Mark the exception only | If more than a third of rows have it, it is not an exception | Status is what people scan for all day |
| C6 | Live or status dot with no data behind it | Delete it | Trace it to a variable in code | Real state, with a text label |
| C7 | Sentence that repeats or narrates what is visible | Delete it | Cover it. Is anything lost? | It prevents a mistake users really make |
| C8 | Numbers on things that have no order | Remove them | Swap two items. If nothing breaks, there was no order | Real steps |
| C9 | Grid, dots or blobs behind content | Plain background | Look at the page with content hidden | A canvas or drawing tool |

## W. Words

Text should sound like someone who works there.

| Code | Tell | Fix | How to check | Leave it when |
|---|---|---|---|---|
| W1 | Slogan or greeting as a page title | The page name, or the useful fact: "4 repairs today" | Could the title sit on another product? | First run, once |
| W2 | Hype: seamless, smart, effortless, next-level | Say what it does | Remove the adjective. If nothing changes, leave it out |  |
| W3 | "Something went wrong" | What failed, the cause if the system knows it, and the next step | Trigger the error | The cause is unknown: say what is still safe, such as "Not sent. Your message is kept as a draft", and give the next step |
| W4 | Submit, OK, Confirm | Verb plus object | Read the button alone, out of context | Cancel and Close |
| W5 | Enum values and internal names on screen | The word customers use | Look for snake case, capitals and service names | A developer tool that needs the raw value |
| W6 | One kind of value in several formats | One format each for date, time, money and unit | List every date and price in the product | Quoted material |
| W7 | Facts chained with dots or bars | Columns, lines or separate elements | Look for · • and a vertical bar between facts | Breadcrumbs |
| W8 | Two tones on one product: formal here, chatty there | Pick one form of address and hold it | Read all strings in one list |  |
| W9 | Invented numbers, ratings, quotes or logos | Real data, or a marked empty slot | Ask where each claim comes from |  |
| W10 | Sample data that is too perfect: short names, round prices, always three items | Use real or realistic data, with the longest name, zero items and an ugly number | Swap in the messiest real record | |
| W11 | Unusual characters used as decoration: ¶, §, long dashes, trailing dots | Plain punctuation, or two sentences | Search strings for characters nobody would type | They carry their normal meaning, as in a range or a minus sign |

## L. Layout

Order comes from distance and edges, not from more boxes.

| Code | Tell | Fix | How to check | Leave it when |
|---|---|---|---|---|
| L1 | Box inside box | One level of border at most | Count borders from the page edge to the text | Dense tables |
| L2 | Edges a few pixels apart | One start edge and one end edge per column | Measure with `getBoundingClientRect` | Optical centering inside a control |
| L3 | The same gap everywhere | Gaps between groups at least twice the gaps inside them | Blur the screenshot. Do groups still show? |  |
| L4 | Actions gathered far from their subject | Each control beside what it changes | Draw a line from button to target | Bulk actions on a selection |
| L5 | Amounts that do not line up | End edge, same decimals, same unit | Scan the column from top to bottom | Phone, order and card numbers, which are names and not amounts |
| L6 | Inner corners that ignore the outer ones | Inner radius = outer radius minus the padding between them | Zoom into a card corner | Pills |
| L7 | Page width changes between tabs | One container | Switch tabs and watch the edges | Reading pages and full-width canvases |
| L8 | Text squeezed while space is free | Give the text the width, let the control stack | Test at 375 and with the longest real string |  |
| L9 | A new font size for each element | Three or four sizes, then weight and color | List distinct font sizes |  |
| L10 | Cards or rows in one list where the price or button sits at a different height each time | Give each part a fixed place, clamp long text, pin the price and action to the end | Mix the shortest and the longest item in one row | Masonry galleries |
| L11 | Scroll inside scroll, or a panel that scrolls both ways | Let the page scroll. If a panel must, use one axis and show a cut-off item at the edge | Scroll with the pointer over every panel | Chat, logs, code, wide tables |
| L12 | A phone screen that is the desktop squeezed | Decide what the phone user needs first, then hide, move or pin the rest | Do the main task with one thumb at 375 | |
| L13 | Screens that could come from different apps: titles, row heights, button shapes, capitals | Settle each one once and apply it to every screen | Put the main screens side by side in one image | A separate product, such as an admin area |
| L14 | Name, date, amount or status that breaks onto a second line in a table cell | Let that column grow, or cut the text and show all of it on focus or tap. One flexible column takes the spare width | Fill the table with the longest real values at 1024 wide | Notes and descriptions |

## I. Identity

Clean is not enough. The screen must belong to this product.

| Code | Tell | Fix | How to check | Leave it when |
|---|---|---|---|---|
| I1 | Everything equally loud | One anchor from the product's own world: a time, a photo, a map, a total | Glance for two seconds. What stayed? | Expert tools, where the data is the anchor |
| I2 | Trend palette nobody chose: purple, or beige with a serif and clay | Colors from the subject, the place or the brand | Ask why this color. "It looks modern" is not a reason | It is the real brand |
| I3 | Color for variety | Neutral first, one meaning per color | Name the meaning of each color aloud | Data series |
| I4 | Sparkle icon on anything smart | Name the result: "Next workout" | Search for sparkle icons |  |
| I5 | Arrows on buttons and links | Remove them | Search labels for arrow characters | Icon-only next and back, external links, chevron on a clickable row |
| I6 | Framework default font, icons and radius | Choose each for this product and record why | Compare with a fresh starter project | A recorded decision |
| I7 | Drawn or generated stand-in for a real photo | The real photo, or a clear empty slot | Would a customer feel misled? | Illustration is the brand style |
| I8 | Plain text list of known brands | Official logos with accessible names |  | No official file. Never redraw a logo |
| I9 | Stock page order: hero, three cards, logos, prices, questions | Order sections by what this visitor asks first | Write the visitor's questions, then compare | The order truly matches |
| I10 | Dark mode made by inverting colors | Set surfaces, text and accent again for dark. Raised layers get lighter, not more shadowed | Compare contrast and depth in both modes | The product has one mode on purpose |

## B. Behavior

What a screenshot does not show.

| Code | Tell | Fix | How to check | Leave it when |
|---|---|---|---|---|
| B1 | Dialog that opens a dialog | A step inside the first one, or a page | Open every dialog and press every button in it | A system prompt |
| B2 | Content jumps on load, hover or selection | Reserve the space, never change weight on selection | Record a load on a slow network |  |
| B3 | Only a small link opens the row | The whole row is the target, inner controls still work | Click the empty part of a row | Rows with text people select |
| B4 | No hover, press or focus feedback | A quiet fill, and a visible focus ring | Use the page with the keyboard only |  |
| B5 | Spinner, then blocks, then content | One skeleton in the final shape | Slow the network down | Very short waits: show nothing |
| B6 | Empty state shown while loading or after a failure | Three separate states: loading, empty, failed | Block the request and look |  |
| B7 | Filters, tabs and sorting lost on refresh | Keep them in the URL, never private data | Set a filter and reload | Temporary choices. A native app has no URL, so restore the last view |
| B8 | Toast for what is already visible | Let the control be the feedback | Do the action. Did the screen already answer? | The result is elsewhere, late or can be undone |
| B9 | Everything fades in, scales or counts up | Move only in response to the user, respect reduced motion | Scroll fast from top to bottom | One planned moment |
| B10 | Two versions of one component | Use the shared one | Put similar screens side by side |  |
| B11 | One filled button too many | One filled button per view, the rest quiet | Count them |  |
| B12 | Form that explains itself only after it fails, or uses a placeholder as the label | Visible label, format hint before typing, error beside its field, typed values kept | Submit it empty, then half wrong | |
| B13 | Buttons with one look for every state | Rest, hover, pressed, focus, disabled, loading. Keep the width while loading and block a second submit | Press twice quickly on a slow network | |
| B14 | Risky action with no warning of its effect, or a bare "Are you sure?" | Say what will happen and to how many items. Offer undo when it is possible | Read the button and dialog without the page behind them | Low-cost actions that can be undone |
| B15 | State shown by color alone | Add text or a shape | View the screen in grayscale | |
| B16 | Heavy default scrollbar that pushes the content when it appears | `scrollbar-width: thin` and `scrollbar-gutter: stable` | Switch between a short page and a long one | Never hide it where people need to know there is more |
| B17 | Red delete link on every row | Neutral in the list, red only on the step that confirms | Blur the screen. If a red column stands out, it reads as a list of errors | A screen whose only purpose is deleting |
| B18 | Fields already red, or already marked correct, before anyone has typed | Style with `:user-invalid` and `:user-valid`, not `:invalid` and `:valid`. Code below | Open the form and touch nothing, type half a value, leave the field, then submit it empty | A saved draft or a server error that is known to be wrong |

### Form validation

```css
.error { display: none; }
.field :user-invalid { border-color: var(--danger); }
.field:has(:user-invalid) .error { display: block; }
```

- Let the browser do the checking: `required`, `type`, `pattern`, `minlength`. Without a constraint the selectors never match.
- The message says what to change. A red border alone is not enough (B15).
- Use `:user-valid` only where a confirmation helps, such as a free username. Green on every field is noise.
- This changes only what people see. In script, set `aria-invalid` and connect the message to the field at the same moment.
- If a form library already tracks touched fields, use its state and do not run both.
- Persian digits: see P10 in `rtl-fa.md`, or a correct number turns red.

## When rules collide

- Fewer words against clarity: clarity wins. Keep the sentence that prevents a mistake.
- Consistency against a better single screen: consistency wins, unless the whole product will change.
- Minimal against findable: findable wins. Do not hide a frequent action to look calm.
- Brand against a rule: the brand wins. Record it so the next pass does not undo it.

## Last question

Put another company's name on the screen. If it still fits, go back to group I.
