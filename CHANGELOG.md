# Changelog

## 1.5.0 (2027-01-01)

- New rule: no error or success color on a field before the user has dealt with it, using `:user-invalid` and `:user-valid` (B18)
- Number fields: a `pattern` that accepts Persian and Arabic digits (P10)
- The scanner finds `:invalid` styles

## 1.4.0 (2026-12-30)

- New rule: dropdown arrow stuck to the edge or on top of the text in RTL (P18), with tested CSS for native selects and custom dropdowns
- The scanner finds backgrounds fixed to the right in RTL files

## 1.3.0 (2026-12-29)

- The skill is now called `zolal-persian-rtl`, so it turns up in searches for Persian and RTL. With the plugin, call it with `/zolal:zolal-persian-rtl`. The repo, the plugin name and the install commands are the same
- "Persian (Farsi) and RTL" now opens every description

## 1.2.0 (2026-12-29)

- Four new rules: table values that wrap (L14), red delete links (B17), `dir="auto"` on table cells (P16), search across ی/ي, ک/ك and the half-space (P17)
- A table of which icons flip in RTL and which stay
- Reports now give `file:line`, mark what was not seen on screen, and never count a skipped check as a pass
- The scanner finds `dir="auto"` on table cells
- README no longer says other tools skip RTL, because some cover parts of it. New sources credited

## 1.1.0 (2026-12-29)

- Three new rules: decorative characters (W11), screens that do not match each other (L13), scrollbars (B16)
- Better exceptions for unknown errors, phone and order numbers, and native apps
- The scanner now finds decorative numbers, grid backgrounds, default beige and success toasts
- Credits added to the README

## 1.0.0 (2026-12-29)

First release.

- 71 rules in six groups: clutter, words, layout, identity, behavior, Persian and RTL
- `scan.py`, a read-only scanner for likely spots in code
- Claude Code plugin and marketplace files
