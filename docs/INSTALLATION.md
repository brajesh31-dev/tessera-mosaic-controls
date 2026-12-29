# Installation

## Source modules

Clone the public source. Serve the folder with any static file server. Import one module from the `controls` directory and render the registered custom element.

## GitHub Packages (after verified release)

Set the scope registry to `https://npm.pkg.github.com` using your approved GitHub authentication configuration. Do not check tokens into source.

```bash
npm install @brajesh31-dev/tessera-mosaic-switch --registry=https://npm.pkg.github.com
npm install @brajesh31-dev/tessera-mosaic-controls --registry=https://npm.pkg.github.com
```

```js
import "@brajesh31-dev/tessera-mosaic-switch";
import "@brajesh31-dev/tessera-mosaic-controls/grid-gap";
```

```html
<tessera-mosaic-switch></tessera-mosaic-switch>
<tessera-grid-gap></tessera-grid-gap>
```

The package files contain the artwork, code and license; no external media or runtime dependencies are required. Source installation works even before registry publication. Download checked archive assets only from the verified GitHub release.
