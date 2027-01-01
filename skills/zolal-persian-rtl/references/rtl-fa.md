# Persian and RTL

Work in this order: direction, then text and numbers, then the groups in `rules.md`. Where the two files differ, this one wins.

| Code | Tell | Fix | How to check |
|---|---|---|---|
| P1 | Page translated, layout still left to right | `lang="fa" dir="rtl"` on the root. The whole shell mirrors: sidebar, logo, steppers, progress, slide-in panels | Compare with the LTR version side by side |
| P2 | Physical sides in styles | Logical properties, or `ms- me- ps- pe- start- end-` in Tailwind | Search for left and right |
| P3 | Arrows still point the Latin way | Back points right, next points left. The icon table below lists the rest | Check every arrow and chevron |
| P4 | Letter spacing, uppercase or italic on Persian | Spacing 0, and size, weight or color for emphasis | Zoom in on joined letters |
| P5 | Three digit systems on one screen | ۰۱۲۳۴۵۶۷۸۹ in text. Latin digits only in codes, URLs and versions | Search for ٤ ٥ ٦ and 0 to 9 in strings |
| P6 | Sign or unit on the wrong side | `<bdi dir="ltr">+۱۲٪</bdi>`, and the unit after the number in reading order | Read each value aloud from the right |
| P7 | Mixed Persian and Latin lines out of order | `<bdi>` around Latin words, codes and user-typed names | Test a sentence that ends in a Latin word and a period |
| P8 | Gregorian dates for users in Iran | `Intl.DateTimeFormat("fa-IR-u-ca-persian")`, week from Saturday | Check date pickers too, not only text |
| P9 | Toman and rial mixed | One unit on every screen. Confirm which one the database stores | A mix-up is a tenfold error, so test one real payment |
| P10 | Inputs that reject Persian digits | Accept Persian, Arabic and Latin digits, then normalize. Use `type="text" inputmode="numeric"` with `pattern="[0-9۰-۹٠-٩]{11}"`, not `type="number"`. Email, phone, card and code fields stay `dir="ltr"` | Type a phone number with a Persian keyboard |
| P11 | Missing half-space, Arabic ي and ك, Latin , and ? | می‌شود، کتاب‌ها، ی، ک، «»، ؟ | Search the strings |
| P12 | System font fallback, or Latin line height | Load a typeface designed for Persian, in every weight you use. Body 1.7 to 1.9, headings 1.3 to 1.5, body 16px or more | Look for clipped dots and a change of typeface mid-line |
| P13 | Translated or bureaucratic Persian | Write what a Persian speaker would say. No می‌باشد، جهتِ، در راستای | Read it aloud to someone |
| P14 | Formal and casual Persian mixed | Choose می‌شود or میشه, شما or تو, once for the product | Read all strings in one list |
| P15 | Ezafe written as ه: «کتابه من» | «کتابِ من» or «کتاب من». The ه ending is only for casual «است»: «این کتابه» | Replace the ه with «است». If the sentence breaks, it is wrong |
| P16 | Column edges that jump because `dir="auto"` sits on the table cell or block | Keep the direction of the cell and wrap only its content: `<td><bdi>…</bdi></td>` | Put a Latin name between two Persian names and look at the edge |
| P17 | Search that misses a word because of its spelling | Compare folded copies: ي as ی, ك as ک, and one treatment of the half-space on both sides. Store and show what the user typed | Search for علی typed with an Arabic keyboard, then for «کتابها» when the data says «کتاب‌ها» |
| P18 | Dropdown arrow stuck to the left edge, or sitting on top of the text | The arrow goes on the end side with the same inset as the text, and the text keeps room for it. Code under "Dropdown arrow" | Open every select and dropdown with the longest option chosen, in RTL and LTR |

C3 applies here too: in RTL the stripe sits on the right, as `border-inline-start`.

## Icons

| Flip | Leave |
|---|---|
| Back, next, and chevrons in rows and breadcrumbs | Play, pause and other media controls |
| Undo, redo, reply, forward, send | Clock, checkmark, search, phone, camera |
| Indent, bulleted list, sidebar toggle | Download, upload and anything vertical |
| Progress and slider fill | Logos, and icons that contain letters or digits |

If the icon set already ships an RTL version, use it. Otherwise flip only the icon, `[dir="rtl"] .icon-flip { transform: scaleX(-1) }`, never its container. Do not do both, or it flips back.

## Dropdown arrow

Three causes, all common after a switch to RTL:

- A plain `<select>` with padding. The browser draws its own arrow at the edge and ignores the padding.
- An arrow set as a background on the `right`. `background-position` does not follow the direction, so the arrow lands on the Persian text.
- An arrow placed with `left` or `right` instead of a logical side.

```css
/* native select */
select {
  appearance: none;
  padding-inline: 16px 44px;
  background: url("chevron.svg") no-repeat right 16px center / 20px;
}
[dir="rtl"] select { background-position: left 16px center; }

/* custom dropdown */
.trigger { position: relative; padding-inline: 16px 44px; }
.trigger .icon { position: absolute; inset-inline-end: 16px; }
```

A down arrow is never flipped. Use the project's own spacing in place of 16 and 44.

## Formats

| Value | Write | Code |
|---|---|---|
| Price | ۴۸۰٬۰۰۰ تومان | `Intl.NumberFormat("fa-IR")` plus the unit |
| Change | <bdi dir="ltr">+۱۲٪</bdi> | wrapped in `<bdi dir="ltr">` |
| Date | ۸ دی ۱۴۰۵ | `fa-IR-u-ca-persian` |
| Duration | ۲ ساعت | one style everywhere |
| Phone | <bdi dir="ltr">۰۹۱۲ ۰۰۰ ۰۰۰۰</bdi> | input stays `dir="ltr"` |

Check that the font has tabular Persian digits before relying on `tabular-nums`. In some families they look too wide.

## Rewrites

| Before | After |
|---|---|
| خوش برگشتی! 👋 | ۴ تعمیر امروز |
| ارسال | ثبت سفارش |
| اوپس! مشکلی پیش آمد | تحویل انجام نشد. کسی خانه نبود. زمان تازه‌ای انتخاب کنید. |
| RETURNED_TO_HUB | برگشت به انبار ونک |
| پیشنهاد هوشمند ✨ | تمرین بعدی |
| کاربر گرامی، ثبت‌نام شما با موفقیت انجام گردید | ثبت‌نام انجام شد |

Give a cause in an error only when the system really knows it.

Words that sell instead of explain: بی‌نظیر، هوشمندترین، تجربه‌ای متفاوت، تنها با یک کلیک، قدرت‌گرفته از هوش مصنوعی.

## Checklist

- [ ] No physical left or right left in styles, and arrows checked one by one
- [ ] Dropdown arrows sit on the end side, away from the edge and the text
- [ ] One digit system, one currency unit, one calendar
- [ ] Inputs accept all three digit forms
- [ ] Letter spacing is 0, and nothing clips at 200% zoom
- [ ] Mixed lines read in the right order, and table edges hold with Latin names in them
- [ ] Search finds the same word with either keyboard
- [ ] One register across the product
