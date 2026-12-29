# Accessibility and input design

- Native labels, form controls and buttons expose names and real state.
- Keyboard access uses native inputs or explicitly managed roving focus where applicable.
- Visual movement is coupled to selected state; text status remains available.
- Reduced motion media queries remove CSS transitions where practical; explicit user-driven motion controls remain meaningful.
- Focus is returned from local dialogs and expandable search, and DOM order is updated when items are reordered.
- Verify pointer, keyboard, reversible state, desktop and narrow layouts before release.
- Screen-reader behavior and every combination of assistive technology have not been exhaustively certified. Report reproducible accessibility issues with the component and environment.

See the repository's browser verification tests for concrete checks.
