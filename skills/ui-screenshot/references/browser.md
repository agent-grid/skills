# Browser capture

Use an available browser automation tool that can set an exact viewport, wait on selectors, evaluate JavaScript, and write a PNG. Prefer an existing authenticated browser session only when the requested state needs it; otherwise use an isolated session so cookies and parallel captures do not leak between runs.

## Readiness and framing

Set the viewport before navigation and again before capture if the tool can reset it. Navigate to the exact URL, wait for the application readiness signal, then scroll the target into view. Use viewport capture for layout evidence and full-page capture only when the requested artifact needs the entire document.

For responsive work, each viewport is a separate capture contract. Do not resize one screenshot to stand in for another viewport.

## Deterministic rendering

Inject this immediately before capture:

```js
(() => {
  const styleId = '__ui_screenshot_freeze__'
  const css = `
    *, *::before, *::after {
      animation: none !important;
      transition: none !important;
      animation-play-state: paused !important;
      caret-color: transparent !important;
    }
  `
  let style = document.getElementById(styleId)
  if (!style) {
    style = document.createElement('style')
    style.id = styleId
    document.head.appendChild(style)
  }
  style.textContent = css
  document.getAnimations().forEach((animation) => animation.pause())
})()
```

Remove only overlays known to be development tooling. Do not hide product errors, banners, consent prompts, or content merely to make the image cleaner.

If the page uses time, random data, rotating content, or network-backed fixtures, make that input deterministic at the application or test-fixture layer. A sleep does not stabilize a looping animation or changing dataset.

## Cleanup

Close isolated sessions. In a shared session, remove the freeze style and restore changed theme, zoom, storage, or navigation state before returning control.
