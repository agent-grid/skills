# Responsive comparison matrix

Follow the repository's required viewport matrix when it has one. Otherwise select the smallest matrix that exercises every affected breakpoint and usage mode:

- one stable desktop viewport
- widths immediately above and below each changed breakpoint
- one representative mobile viewport
- the narrowest supported viewport when overflow or wrapping is plausible

Add orientations, themes, zoom levels, or reduced-motion states only when the change can behave differently there. Each added variant multiplies before and after captures, so tie it to a concrete risk.

At every width inspect horizontal overflow, clipping, overlap, wrapping, responsive visibility, modal bounds, sticky-element occlusion, typography, and mobile target size. A desktop-only image cannot prove a responsive layout.

Name artifacts predictably, for example:

```text
before-<state>-<width>x<height>-<theme>-<base-short-sha>.png
after-<state>-<width>x<height>-<theme>-<head-short-sha>.png
```

Do not resize desktop screenshots into mobile evidence. Set and verify each viewport before driving the state.
