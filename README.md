# Tessera Mosaic Controls
Original reusable glazed ceramic UI controls with real reversible mechanical interactions.

[Live gallery](https://brajesh31-dev.github.io/tessera-mosaic-controls/)

![Original tile tray](assets/switch-tray.webp)

## Current catalogue
- [Mosaic Switch](controls/mosaic-switch.mjs) — Tap the glazed tile to move between two physical sockets and toggle real boolean state.
- [Glaze Stepper](controls/glaze-stepper.mjs) — Move the tactile rail carriage through six bounded integer positions using pointer or keyboard.
- [Tile Choice](controls/tile-choice.mjs) — Select one of three mosaic sockets with an interruptible moving tile and native radio input.

## Local development
Run `python -m http.server 8000` and `node --test tests/*.test.mjs`. Each control is a dependency-free native custom element with its original WebP artwork embedded.

## Package preparation
`node scripts/prepare-packages.mjs /tmp/tessera-build` builds independent and umbrella packages offline. Registry availability is verified only at release. Target: 169 controls.

## Rights and accessibility
Original generated artwork. MIT code; see NOTICE and SKILL.md. Native keyboard and pointer input, accessible state and reduced motion are tested.
