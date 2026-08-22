# Electron capture

Capture the real Electron renderer through the Chrome DevTools Protocol when the UI depends on preload APIs, desktop authentication, or native application state. Loading the renderer URL in an ordinary browser is not equivalent when Electron APIs affect the state.

## Connect to the intended renderer

Launch the intended build with remote debugging enabled, or attach to an already authorized development instance. Discover the current launch's endpoint from fresh process output or the application's documented mechanism, validate that the endpoint responds, and select the renderer by its exact URL or another stable identity. Do not select the first CDP target blindly.

If the application permits only one instance or binds a fixed port, capture revisions sequentially. Tear down the first process group and verify that its ports are released before starting the next revision.

## Capture and restore

Use the same capture contract, deterministic rendering injection, and visual inspection as the browser workflow. CDP screenshots can reflect the renderer's device pixel ratio, so retain the native output and report its actual dimensions rather than rescaling it to the logical viewport.

When attaching to a shared app:

- save the original theme and other persistent settings before changing them
- close modals and remove the animation-freeze style after capture
- restore every persistent setting and verify the restored value
- disconnect the automation client without closing the user's app unless shutdown was authorized

Do not use an operating-system window screenshot when CDP can capture the renderer. Window capture can include occlusion, shadows, unrelated windows, or permission prompts and is harder to reproduce.
