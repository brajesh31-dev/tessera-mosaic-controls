# Tessera Mosaic Controls

**Small pieces. Big motion.** A dependency-free collection of independent native Web Components with original glazed ceramic artwork and genuine reversible interactions.

[Live interactive gallery](https://brajesh31-dev.github.io/tessera-mosaic-controls/) · [Source repository](https://github.com/brajesh31-dev/tessera-mosaic-controls) · [MIT license](LICENSE)

![Tessera glazed ceramic tray](assets/switch-tray.webp)

| Collection | Value |
|---|---:|
| Independent controls | 169 |
| Original WebP layers | 338 |
| Runtime dependencies | 0 |
| Packages prepared for verification | 170 (169 individual + umbrella) |
| Release status | Candidate — registry verified only after successful release workflow |

## Contents

- [Installation and standalone use](#installation-and-standalone-use)
- [Catalogue by category](#catalogue-by-category)
- [Design and engineering](#design-and-engineering)
- [Testing](#testing)
- [Full catalogue](#full-catalogue)
- [Documentation](#documentation)
- [License](#license)

## Installation and standalone use

Every control is a self-contained ES module. It registers a custom element with Shadow DOM, embeds its own WebP assets and needs no framework.

```js
import "./controls/mosaic-switch.mjs";
```

```html
<tessera-mosaic-switch></tessera-mosaic-switch>
```

GitHub Packages install commands are listed in [Packages](docs/PACKAGES.md); use them after the release and registry are verified. For local package preparation:

```bash
node scripts/prepare-packages.mjs /tmp/tessera-candidate --release
```

The umbrella offers subpath imports so an application can load only the desired module. Read [Installation](docs/INSTALLATION.md) for examples.

## Catalogue by category

| Category | Controls |
|---|---:|
| Accessibility | 18 |
| Display | 19 |
| Feedback | 6 |
| Files | 4 |
| Forms | 44 |
| Measurement | 25 |
| Mechanisms | 14 |
| Navigation | 14 |
| Records | 16 |
| Timing | 9 |

## Design and engineering

Handcrafted Mediterranean faience inspires the ivory, cobalt, coral and emerald visual grammar. Physical motion represents real control state, not a video approximation. Each piece is independent, reversible where appropriate, and uses native buttons, forms, sliders, focus or pointer input.

```mermaid
flowchart LR
    A[Native input] --> B[Control state]
    B --> C[Semantic output]
    B --> D[Layered ceramic motion]
    E[Reset] --> B
```

The gallery loads the catalogue and registers individual source modules; the components never need to fetch artwork at runtime. The original WebPs are also retained under assets/ for review.

## Testing

```bash
node --test tests/*.test.mjs
python -m pip install playwright==1.58.0
python -m playwright install --with-deps --only-shell chromium
python tests/browser.py
```

Source checks verify registrations, all original WebP signatures and exact embedded artwork coverage. Browser tests exercise the actual gallery at 930, 390 and 320 px in normal and reduced-motion mode, including reversible inputs and no page overflow. Package preparation and offline installs verify exact source bytes. CI, Pages and the release workflow provide independent remote verification. Accessibility checks are not a claim of exhaustive assistive-technology certification.

## Full catalogue

- [Mosaic Switch](controls/mosaic-switch.mjs) — Tap the glazed tile to move between two physical sockets and toggle real boolean state.
- [Glaze Stepper](controls/glaze-stepper.mjs) — Move the tactile rail carriage through six bounded integer positions using pointer or keyboard.
- [Tile Choice](controls/tile-choice.mjs) — Select one of three mosaic sockets with an interruptible moving tile and native radio input.
- [Tile Toggle Trio](controls/tile-toggle-trio.mjs) — Three independently operated ceramic discs with real multiselect and all/none actions.
- [Count Stack](controls/count-stack.mjs) — Add or remove actual illustrated slabs with a bounded 0–5 counter.
- [Hinged Disclosure](controls/hinged-disclosure.mjs) — Reveal actual detail content through a moving ceramic lid, and close it again.
- [Ceramic Tabs](controls/ceramic-tabs.mjs) — Change real content panels with a moving tile marker and standard tab keyboard navigation.
- [Calendar Tile](controls/calendar-tile.mjs) — Pick and step actual calendar dates with leap-day support.
- [Sliding Cap](controls/sliding-cap.mjs) — Reveal and re-mask a fictional sample label with a moving ceramic cap.
- [Mosaic Search](controls/mosaic-search.mjs) — Filter four real sample tile names with animated ceramic magnifier and clear.
- [Tile Progress](controls/tile-progress.mjs) — Adjust actual bounded completion with a growing glazed tile bar.
- [Photo Intake](controls/photo-intake.mjs) — Choose and decode a local PNG, JPEG or WebP with a sliding ceramic release tab.
- [Ceramic Sorter](controls/ceramic-sorter.mjs) — Reorder actual sample tile records by name or weight and reverse with moving labels.
- [Dual Stops](controls/dual-stops.mjs) — Two independent bounds with physical ceramic stops that cannot cross.
- [Tile Note](controls/tile-note.mjs) — Save a local note snapshot, clear it and undo with a movable glazed envelope cover.
- [Tile Time Dial](controls/tile-time-dial.mjs) — Render real hour and minute angles for a chosen local sample time.
- [Ceramic Color Blend](controls/ceramic-color-blend.mjs) — Mix three actual RGB values, compute exact hex, and preview a tinted glazed disc.
- [Tile Copy](controls/tile-copy.mjs) — Copy an exact user-entered local text value with a ceramic stamp motion.
- [Tile Comparison](controls/tile-comparison.mjs) — Reveal two actual original tile images with a moving divider and keyboard support.
- [Contrast Preview](controls/contrast-preview.mjs) — Compute actual relative-luminance ratio and preview native foreground/background colors.
- [Tile File Queue](controls/tile-file-queue.mjs) — Select up to three local image file names, ignore duplicates and remove individually.
- [Ceramic Pagination](controls/ceramic-pagination.mjs) — Navigate actual page content through independent ceramic arrow buttons.
- [Inline Tile Label](controls/inline-tile-label.mjs) — Edit a local label with save, cancel and keyboard Enter/Escape.
- [Mosaic Tag Editor](controls/mosaic-tag-editor.mjs) — Add and remove up to four unique local tags in glazed ceramic pockets.
- [Letter Tally](controls/letter-tally.mjs) — Count Unicode code points and whitespace-delimited words in a local caption.
- [Number Format Tile](controls/number-format-tile.mjs) — Format an actual numeric input for US, Indian or German number conventions.
- [Tile History](controls/tile-history.mjs) — Adjust a value with true undo, redo and branching revisions.
- [Split Action](controls/split-action.mjs) — Select a local action and apply it explicitly, without changing the applied state on selection.
- [Address Validation](controls/address-validation.mjs) — Validate native email syntax locally without sending or checking ownership.
- [Reading Zoom](controls/reading-zoom.mjs) — Adjust actual font size with a moving ceramic reading loupe.
- [Pair Transfer](controls/pair-transfer.mjs) — Transfer three local ceramic tiles between two exclusive pockets; keyboard selection, genuine ownership and reversal.
- [Aspect Ratio Tile](controls/aspect-ratio-tile.mjs) — Change actual width and height proportions in an illustrated ceramic proof frame.
- [Threshold Dial](controls/threshold-dial.mjs) — Move a dial needle and adjustable threshold marker; compare actual local values without controlling hardware.
- [Date Span](controls/date-span.mjs) — Measure actual calendar-day intervals, including leap days and reversed/empty input validation.
- [Currency Label](controls/currency-label.mjs) — Format an entered amount as USD, INR, EUR or JPY without changing its numeric value or claiming conversion.
- [Setup Path](controls/setup-path.mjs) — Complete a validated three-step local configuration, inspect the review, confirm and go back to edit.
- [Tile Export](controls/tile-export.mjs) — Edit three bounded quantities and download actual local JSON or CSV records.
- [CSV Intake](controls/csv-intake.mjs) — Validate a local two-column CSV and display accepted records; invalid files preserve the previous data.
- [Command Palette](controls/command-palette.mjs) — Filter local text actions, navigate options with arrows and execute real transformations using Enter or pointer.
- [Shortcut Recorder](controls/shortcut-recorder.mjs) — Capture a local modifier-plus-key combination only with explicit recording focus; cancel, save and clear.
- [Split Workspace](controls/split-workspace.mjs) — Adjust two genuine panel widths using a ceramic divider and bounded keyboard range or presets.
- [Ceramic Tooltip](controls/ceramic-tooltip.mjs) — Display a real care hint with hover, focus or tap; dismiss using Escape.
- [Directional Joystick](controls/directional-joystick.mjs) — Set local two-axis coordinates by dragging a ceramic knob or using standard keyboard arrows, bounded ranges and centering.
- [Image Turn](controls/image-turn.mjs) — Rotate actual original illustrated artwork in a ceramic frame by reversible quarter turns.
- [Text Direction](controls/text-direction.mjs) — Preview text in native automatic, left-to-right or right-to-left direction, with a responsive arrow tile.
- [Fraction Wheel](controls/fraction-wheel.mjs) — Choose a numerator and denominator, display exact reduced fractions and proportional arc and percentage.
- [Angle Converter](controls/angle-converter.mjs) — Move a ceramic protractor needle through 0–180 degrees and calculate the corresponding radian value.
- [Stock Code](controls/stock-code.mjs) — Normalize a local identifier into four ceramic slots, validate the two-letter/two-digit pattern, and edit or reset.
- [Time Offset](controls/time-offset.mjs) — Compare a UTC reference time with fixed offsets, calculating previous, same and next calendar days without implying DST rules.
- [Image Fit](controls/image-fit.mjs) — Change actual image containment, cropping, stretching and vertical anchor of original portrait artwork.
- [Duration Convert](controls/duration-convert.mjs) — Convert whole seconds, minutes or hours to exact seconds and normalized hours, minutes and seconds.
- [Text Replace](controls/text-replace.mjs) — Replace literal case-sensitive matches in a local string, show the exact result and restore the original with Undo.
- [Grid Density](controls/grid-density.mjs) — Reflow six illustrated ceramic tiles into real two-, three- or four-column grids.
- [Numeric Scrub](controls/numeric-scrub.mjs) — Drag a glazed carriage with bounded relative motion, use keyboard increments or enter an exact integer.
- [Bookmark Rack](controls/bookmark-rack.mjs) — Save or remove sample page bookmarks, move through real content and jump to a saved pocket.
- [Paragraph Indent](controls/paragraph-indent.mjs) — Adjust actual first-line indentation on editable sample text within a handcrafted proof board.
- [Scale Gauge](controls/scale-gauge.mjs) — Calculate exact scaled print dimensions in millimeters with a moving ceramic gauge marker.
- [Page Sequence](controls/page-sequence.mjs) — Parse bounded page ranges, reject invalid intervals and show sorted unique page numbers.
- [Print Bleed](controls/print-bleed.mjs) — Calculate outer print dimensions and show actual proportional trim and bleed geometry.
- [Number Base Converter](controls/number-base.mjs) — Validate nonnegative integer digits and convert exactly between binary, octal, decimal and hexadecimal.
- [Sample Reveal](controls/sample-reveal.mjs) — A reversible ceramic eye reveals or conceals a fixed practice code without storing any real secrets.
- [Quarter Calendar](controls/quarter-calendar.mjs) — Navigate exact calendar quarters with leap-day-aware day counts and a moving ceramic month marker.
- [Day-Night Theme](controls/day-night-theme.mjs) — Rotate a ceramic sun-and-moon medallion to switch the actual scoped sample theme.
- [Ceramic Stopwatch](controls/ceramic-stopwatch.mjs) — A real elapsed-time stopwatch with a rotating ceramic needle, pause, resume and reset.
- [Set Overlap](controls/set-overlap.mjs) — Compute unique overlapping comma-separated values using a physical two-bowl ceramic tray.
- [Master Check](controls/master-check.mjs) — A native mixed-state master checkbox with individually moving ceramic tick marks.
- [Temperature Unit](controls/temperature-unit.mjs) — Convert real Celsius, Fahrenheit and Kelvin values with a physical ceramic gauge and absolute-zero validation.
- [Line Height](controls/line-height.mjs) — Adjust actual sample typography leading using a movable ceramic rail grip.
- [Case Stamp](controls/case-stamp.mjs) — Transform local Unicode text to uppercase, lowercase or simple title case with a moving ceramic stamp.
- [Ceramic Rating](controls/ceramic-rating.mjs) — A native five-star radio rating that fills physical ceramic sockets; clear or adjust with keyboard.
- [Ceramic Accordion](controls/ceramic-accordion.mjs) — Three physical hinged ceramic doors expose actual mutually exclusive disclosure content.
- [Context Stamp](controls/context-stamp.mjs) — Open a keyboard-accessible local menu by click or right click and apply actual sample text alignment.
- [Border Proof](controls/border-proof.mjs) — Preview actual CSS border styles and widths within an articulated ceramic frame.
- [File Size Unit](controls/file-size-unit.mjs) — Convert nonnegative integer bytes into binary or decimal storage units, with exact integer rounding.
- [Bit Tile](controls/bit-tile.mjs) — Toggle ten individual physical tiles to edit a real ten-bit value and see its binary and decimal representations.
- [Palette Swap](controls/palette-swap.mjs) — Swap actual foreground and background color inputs with reversible ceramic movement and scoped preview.
- [Font Weight](controls/font-weight.mjs) — Change actual sample CSS font weight with a movable ceramic swatch across five sockets.
- [Text Limit](controls/text-limit.mjs) — Limit a local text preview by complete Unicode graphemes while preserving the original editor contents.
- [Digit Entry](controls/digit-entry.mjs) — A four-digit local demo field supports paste, keyboard movement, deletion and clearing; no credential submission.
- [Text Slice](controls/text-slice.mjs) — Select a Unicode-safe substring using two physical ceramic ruler cursors and real grapheme indices.
- [Ceramic Countdown](controls/ceramic-countdown.mjs) — An actual one-to-sixty-second countdown with flowing sand, pause, resume, reset and finish state.
- [Column Visibility](controls/column-visibility.mjs) — Show and hide real semantic table columns with independent moving ceramic shutters; preserve at least one.
- [Priority Lift](controls/priority-lift.mjs) — Choose a ceramic nameplate and move it up or down to reorder the actual list with FLIP motion.
- [Phrase Finder](controls/phrase-finder.mjs) — Find literal text matches, highlight them in the actual proof and navigate cyclically with a moving loupe.
- [Motion Duration](controls/motion-duration.mjs) — Choose actual 150, 400 or 1000 ms transitions for reversible ceramic carriage motion; respects reduced motion.
- [Bearing Snap](controls/bearing-snap.mjs) — Enter a real clockwise bearing, view nearest eight-point direction, or snap to 45° intervals.
- [Local Draft](controls/local-draft.mjs) — Explicitly save, restore or delete a non-sensitive local sample note in browser storage only.
- [Date Format](controls/date-format.mjs) — Format valid UTC calendar dates as ISO, long, or day/month/year, moving a ceramic selector tab.
- [Tile Area](controls/tile-area.mjs) — Count real square tiles and compute their exact cm² and m² surface area with individual moving tiles.
- [Letter Spacing](controls/letter-spacing.mjs) — Adjust actual CSS letter spacing with a moving ceramic carriage and readable sample.
- [Image Zoom Lens](controls/image-zoom-lens.mjs) — Drag a real magnifying lens across an original painted ceramic mural, adjust actual zoom and keyboard sliders.
- [Tag Combobox](controls/tag-combobox.mjs) — Search and select up to three distinct suggested tags with keyboard navigation and removable chips.
- [Week Pattern](controls/week-pattern.mjs) — Select actual weekly day flags with individual moving ceramic tokens and weekday/weekend presets.
- [Toast Shelf](controls/toast-shelf.mjs) — Manage a real local two-notice queue, dismiss in order and undo dismissal using a ceramic letter shelf.
- [Scroll Meter](controls/scroll-meter.mjs) — Control actual scrollable note content with synchronized range and moving ceramic scroll thumb.
- [Viewport Stepper](controls/viewport-stepper.mjs) — Resize the actual sample container and see CSS container-query column changes within a movable ceramic frame.
- [Hold Seal](controls/hold-seal.mjs) — Hold a physical ceramic seal for 700 ms; early release cancels and confirmed local state can be undone.
- [Confirm Box](controls/confirm-box.mjs) — Open an accessible native modal, cancel or confirm a reversible local action, and return focus.
- [Repeat Knob](controls/repeat-knob.mjs) — Increase or decrease a real bounded value through click, keyboard or press-and-hold repeat.
- [Breadcrumb Path](controls/breadcrumb-path.mjs) — Navigate an actual local nested collection and return using functional breadcrumb buttons with a moving ceramic marker.
- [Branch Explorer](controls/branch-explorer.mjs) — Expand and collapse a real two-level tree with roving keyboard focus, select leaf paths and animate a ceramic branch token.
- [Mural Carousel](controls/mural-carousel.mjs) — Explore two original ceramic murals with reversible slide transitions, swipe, pointer dragging, buttons and keyboard.
- [Format Switches](controls/format-switches.mjs) — Toggle actual bold, italic and underline independently with tactile ceramic tokens.
- [Number Keypad](controls/number-keypad.mjs) — Enter local numeric values through a twelve-key ceramic keypad or direct typing; preserve leading zeros and clear/delete.
- [Task Spinner](controls/task-spinner.mjs) — Start or cancel an actual two-second local demonstration with spinning ceramic rotor and accessible progress.
- [Hue Dial](controls/hue-dial.mjs) — Rotate a ceramic color wheel and apply an actual HSL hue swatch at fixed saturation and lightness.
- [Focus Ring](controls/focus-ring.mjs) — Customize an actual input focus outline color and width, then test real keyboard focus.
- [Character Map](controls/character-map.mjs) — Insert Unicode characters into an actual editor at its caret, supporting selected-text replacement.
- [Tri-State Filter](controls/tri-state-filter.mjs) — Choose ignore, include or exclude to filter real sample tile records with a moving ceramic token.
- [Fixed Allocation](controls/fixed-allocation.mjs) — Allocate five fixed units between two groups with synchronized physical tiles and exact total.
- [Text Clamp](controls/text-clamp.mjs) — Expand or clamp actual reading text to two lines with a reversible ceramic cover.
- [Slug Preview](controls/slug-preview.mjs) — Convert a local title to an ASCII URL slug using Unicode normalization and show a safe path preview.
- [Matrix Select](controls/matrix-select.mjs) — Choose actual nine-cell coordinates, select diagonal or all, and clear the native checkbox matrix.
- [Paste Ledger](controls/paste-ledger.mjs) — Load local tab-separated text as a real small table, validate row widths and preserve previous data on invalid input.
- [Popover Settings](controls/popover-settings.mjs) — Edit a local settings draft in a native popover, apply or discard pending choices.
- [Slot Picker](controls/slot-picker.mjs) — Pick a real radio slot from sample availability; unavailable slots are disabled and selection can be cleared.
- [Precision Step](controls/precision-step.mjs) — Round exact decimal text half-away from zero with zero to four decimal places and a moving dial.
- [Page Size](controls/page-size.mjs) — Browse seven sample tile records with selectable page sizes and bounded navigation.
- [Facet Filter](controls/facet-filter.mjs) — Combine two independent glaze and finish filters across a real sample collection.
- [Undo Clear](controls/undo-clear.mjs) — Clear an editable studio note and restore its exact last text with undo.
- [Field Error Summary](controls/field-error-summary.mjs) — Validate three local fields, display real actionable errors, and focus each incorrect input.
- [Opacity Proof](controls/opacity-proof.mjs) — Adjust actual image opacity over a checkerboard, including transparent and opaque endpoints.
- [Selection Limit](controls/selection-limit.mjs) — Select up to three of five materials using native checkboxes and a real animated ceramic capacity tray.
- [Range Validator](controls/range-validator.mjs) — Validate two numeric limits, apply only ordered valid values, and restore the last saved range.
- [Record Editor](controls/record-editor.mjs) — Edit actual local record fields with explicit save, cancel and independent record selection.
- [Scope Search](controls/scope-search.mjs) — Search real sample records by title, finish, material or all fields with a moving ceramic loupe.
- [Schedule Overlap](controls/schedule-overlap.mjs) — Compare two real same-day time intervals and calculate overlapping minutes using animated ceramic bars.
- [Rule Checklist](controls/rule-checklist.mjs) — Validate a sample reference code against three live rules with moving checkmark tiles.
- [Template Fields](controls/template-fields.mjs) — Insert named values into a text template, show the exact rendered string and count unresolved placeholders.
- [Field Array](controls/field-array.mjs) — Add, edit and remove a real set of up to four material fields with reversible removal.
- [Date Presets](controls/date-presets.mjs) — Apply exact seven-day, week and month presets using a reference date and UTC arithmetic.
- [Image Focal Point](controls/image-focal-point.mjs) — Move an actual cropped mosaic artwork horizontally and vertically, with exact center reset.
- [Dependent Select](controls/dependent-select.mjs) — Choose a real collection and dependent item list; changing the parent resets an invalid choice.
- [Row Range Select](controls/row-range-select.mjs) — Select individual rows with native checkboxes or Shift-click a contiguous range of actual records.
- [Field Difference](controls/field-difference.mjs) — Compare two editable fields with a saved baseline, highlight exact changed fields, and revert or save.
- [Sticky Column](controls/sticky-column.mjs) — Pin the first column of a real scrollable ledger, and move the glaze clasp to reflect its state.
- [Range Brush](controls/range-brush.mjs) — Brush an inclusive range of five visible sample records and calculate the exact total.
- [Stroke Pattern](controls/stroke-pattern.mjs) — Adjust a real SVG stroke pattern and width with a moving ceramic pointer.
- [Snap Tile](controls/snap-tile.mjs) — Move a glazed tile into nine real grid positions by drag, click or keyboard.
- [Motion Scrubber](controls/motion-scrubber.mjs) — Scrub a paused ceramic carriage animation through exact keyframes, in either direction.
- [Lock Panel](controls/lock-panel.mjs) — Lock a real fieldset without changing its values and unlock to edit again.
- [Interval Timer](controls/interval-timer.mjs) — Run real alternating work and rest intervals with a ceramic dial, pause, resume and reset.
- [Tab Order](controls/tab-order.mjs) — Move real keyboard-focusable tabs in the DOM, with a ceramic selected tab and exact order.
- [Line Compare](controls/line-compare.mjs) — Compare two editable line lists exactly using longest common subsequence, with real inserted and deleted lines.
- [Drag Reorder](controls/drag-reorder.mjs) — Reorder actual records by dragging a ceramic grip or using the keyboard; DOM order changes.
- [Expandable Search](controls/expandable-search.mjs) — Reveal a working search field with focus, actual filtered records, and Escape to close.
- [Autosize Note](controls/autosize-note.mjs) — Type a real multiline note and watch the textarea grow or shrink, with an illustrated preview.
- [Easing Preview](controls/easing-preview.mjs) — Play and reverse an actual Web Animations ceramic swallow with adjustable easing and duration.
- [Grid Gap](controls/grid-gap.mjs) — Change the actual CSS row and column spacing between illustrated ceramic tiles.
- [Transform Origin](controls/transform-origin.mjs) — Rotate a real ceramic paddle around independently selectable horizontal and vertical CSS origins.
- [Gradient Angle](controls/gradient-angle.mjs) — Rotate an actual two-color CSS gradient inside a glazed ceramic ring, with editable colors and swap.
- [Shadow Proof](controls/shadow-proof.mjs) — Adjust real horizontal, vertical and blurred drop-shadows applied to a raised ceramic medallion.
- [Image Mask](controls/image-mask.mjs) — Choose and resize a real CSS clipped shape over an original ceramic scene.
- [Grid Navigator](controls/grid-navigator.mjs) — Navigate a true roving-focus ceramic grid, keeping keyboard focus and committed selection independent.
- [Recent Search](controls/recent-search.mjs) — Search sample tiles and repeat or clear the last three distinct searches in this local control session.
- [Delta Gauge](controls/delta-gauge.mjs) — Calculate the exact signed integer difference between baseline and current values and swap them.
- [Swipe Confirm](controls/swipe-confirm.mjs) — Confirm by dragging a ceramic seal beyond a release threshold or use the native action; short gestures cancel and undo restores.
- [Two-Sided Tile](controls/two-sided-tile.mjs) — Flip two original ceramic faces using a real interruptible 3D rotation and native button.
- [Pull Drawer](controls/pull-drawer.mjs) — Pull a ceramic drawer down to reveal a note, and back up to close, with an accessible native toggle.
- [Text Alignment](controls/text-alignment.mjs) — Apply actual CSS left, center, right or justified alignment to editable sample text.
- [Ellipsis Toggle](controls/ellipsis-toggle.mjs) — Switch real CSS single-line ellipsis to full wrapping while preserving the complete string.
- [Tile Alignment](controls/tile-alignment.mjs) — Move a glazed tile with real flex start, center and end alignment and interruptible FLIP animation.
- [Dual Sort](controls/dual-sort.mjs) — Sort real sample records by primary and secondary keys, with reversible direction and stable ties.
- [Matching Fields](controls/matching-fields.mjs) — Compare two sample text fields exactly and signal a match with moving ceramic links.
- [Live Status](controls/live-status.mjs) — Switch a local demo between ready, working, complete and error using a visible and accessible live status.
- [Draft Guard](controls/draft-guard.mjs) — Guard a real local draft with a native dialog offering save, discard or cancel before switching records.
- [Persistent Preference](controls/persistent-preference.mjs) — Explicitly save, restore or clear demo preferences in local browser storage only.
- [Reset Scope](controls/reset-scope.mjs) — Reset independently editable numerical groups without disturbing the other group, or reset both.
- [Review Seal](controls/review-seal.mjs) — Confirm a real immutable local review snapshot, undo confirmation, and invalidate it on any edit.

## Documentation

- [Architecture](docs/architecture.md) · [Installation](docs/INSTALLATION.md)
- [Packages and commands](docs/PACKAGES.md) · [Accessibility](docs/ACCESSIBILITY.md)
- [Release checklist](docs/RELEASE-CHECKLIST.md) · [Changelog](CHANGELOG.md)
- [Contributing](CONTRIBUTING.md) · [Security](SECURITY.md) · [Code of conduct](CODE_OF_CONDUCT.md)

## License

Original code is MIT; original independently generated artwork is documented in [NOTICE](NOTICE.md). No third-party franchise art or protected music is included.
