# Architecture

## Module boundaries

Each of the 169 controls owns its state, Shadow DOM, styles, embedded art and reset behavior. An independent module registers exactly one custom element. Do not import another control merely to render a decorative effect. The catalogue is data for the gallery and the package generator, not a runtime dependency of individual components.

```mermaid
flowchart TD
    Cat[catalog.json] --> Gallery[gallery.mjs]
    Gallery --> Modules[Independent control modules]
    Native[Native input] --> State[Local state]
    State --> UI[Accessible text and native semantics]
    State --> Motion[CSS or Web Animations]
    Assets[Original WebP files] --> Modules
    Modules --> Packs[Individual and umbrella package preparation]
```

## Rendering and state

Original WebP artwork is retained in assets/ and embedded into each module. Native inputs update actual state and a ceramic mechanism moves to reflect that state. Independent reset callbacks restore only their component, except explicitly marked local-storage operations. Pointer capture supports reversible gestures; keyboard interactions use native controls and scoped focus. Reduced-motion users can operate the same features.

## Testing and distribution

Source tests enforce unique registrations, actual WebP signatures and exact embedded asset correspondence. Browser checks use six viewport/motion configurations. The generator prepares npm sources with precise metadata, individual import paths, and umbrella subpath exports. GitHub Actions verifies static Pages and distribution archives. Release only after all package and browser gates; do not overwrite a released version.
