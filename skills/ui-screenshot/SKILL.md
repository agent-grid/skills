---
name: ui-screenshot
description: Capture and visually verify one deterministic browser or Electron UI state. Use for a single screenshot artifact or as the capture layer for a comparison workflow; use pr-screenshots for merge-base-versus-HEAD PR orchestration.
---

# UI Screenshot

Produce a truthful image of one reproducible UI state. A written screenshot plan or a successfully created PNG is not completion; inspect the rendered image and recapture until it matches the requested state.

## Capture contract

Before driving the UI, record:

- the browser URL or Electron renderer target
- the state to show and a readiness signal that proves it is ready
- the viewport width and height
- the theme, locale, test data, authentication state, and scroll position
- the output path and expected visible result

Do not silently substitute a different state when data, authentication, or a required build is unavailable. Preserve the user's authorization boundaries, and prefer local, preview, or test data over production mutations.

## Capture

1. Read [references/browser.md](references/browser.md) for a browser page or [references/electron.md](references/electron.md) for a desktop renderer.
2. Verify the running build or URL is the intended source revision.
3. Set the viewport explicitly and drive the UI to the capture contract.
4. Wait on a semantic readiness signal. Do not treat a fixed delay or network idle alone as proof that application state is ready.
5. Immediately before capture, disable animations and transitions, pause Web Animations, hide the caret, and remove only known development overlays that are not part of the product.
6. Capture to the requested path without resizing away device-pixel-ratio output.
7. Restore any theme, modal, animation, or persistent setting changed in a shared application.

Use stable selectors such as roles, labels, landmarks, or test IDs. If a stable selector is missing and source changes are in scope, add an accessible selector rather than relying on coordinates.

## Verify the artifact

Open every image and check it visually. Confirm:

- the intended state, data, theme, viewport, and scroll target are visible
- loading indicators, tooltips, focus rings, cursors, dev overlays, and unrelated windows are absent unless requested
- content is not clipped, overlapped, blurred, or horizontally overflowing
- text and controls are legible and the image framing explains the state
- the file is a non-empty image with the expected pixel dimensions

Recapture after fixing any mismatch. Report the artifact path, actual dimensions, source revision or URL, capture contract, and any limitation that remains.
