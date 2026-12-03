# Terminal interfaces

For building or reviewing a TUI or the visible output of a CLI: lists, tables, panels, prompts, status lines. The terminal is a medium with its own materials: cells, box-drawing characters, a limited palette, a keyboard. A framework's default widget is a placeholder, not the finished screen.

## Hierarchy

- Build hierarchy with spacing (blank lines, indents, column gutters) and a ladder of text colors first: bright for primary content, dim for secondary, faint for chrome. A border is the heaviest device a terminal has. Keep it for the one or two areas that must read as containers.
- Pick one family of box-drawing characters (light, heavy, double, or rounded) and do not mix families on one screen.
- Choose one look and keep it on every screen, prompt, help line, and empty state: quiet monochrome with one accent, a polished product CLI, a committed retro terminal, or a dense operations grid.

## Color

- Define the palette as roles: background layers, the text ladder, an accent, and the states (success, warning, error). Give each role a 256-color fallback. Truecolor is not guaranteed.
- Do not assume the background. The screen works on dark and light terminal themes, or the project says which it supports.
- Honor `NO_COLOR` by dropping color only. When stdout is not a TTY, drop color, bold, and cursor control too. Spacing and labels keep the hierarchy.

## Cells, not characters

Measure and truncate by cell width, not by code points. East Asian wide characters take two cells, combining marks take none, and emoji vary by terminal. Check one render with a wide script such as Korean and one with emoji, at 80 columns. Redraw on resize, and decide what happens below the minimum width.

## The keyboard

There is no pointer. Focus, selection, and activation are each visible at a glance; the hardware cursor alone is not a focus state. Every interactive widget has its focused, selected, disabled, loading, empty, and error look. The available keys show on screen, in a help line or a footer.

## When the terminal is short

Decide which region gives way when the height shrinks, what collapses first, and the minimum height below which the screen degrades on purpose. Otherwise the chrome crushes the content or pushes the prompt out of view.

## Check it

Render at 80×24 and 120×40, and at the sizes the product targets, and paste the captured output as the evidence. A claim with no render at a named size is not checked.

---
Adapted from `references/tui-craft.md` of `omh-frontend` (rlaope/oh-my-hermes, MIT), reworded and shortened. See `../THIRD_PARTY.md`.
