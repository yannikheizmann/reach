# reach — website

The landing page for reach. Plain HTML, CSS and JavaScript: no build step, no dependencies.

```sh
open index.html                 # works straight from disk
python3 -m http.server 8080     # or serve this folder
```

## Download and preview links

Neither the app nor the web preview exists yet, so the buttons are marked "soon".
When they do, set the URLs at the top of `js/main.js`:

```js
const LINKS = {
  download: "https://…",
  preview: "https://…",
};
```

Every "Download" and "Web preview" button on the page picks these up and drops its "soon" label.

## Logo

The mark is generated, not drawn. `js/mark.js` holds the arm shape traced from the source
poster (sixteen arms, long and short alternating) plus three numbers that depart from it: how
far the left and right arms are stretched, and how flat the outer end of each bulb is. A
sturdier variant of the same mark is used at small sizes. After changing it, regenerate the SVG files and the
inline copies in `index.html`:

```sh
node tools/build-mark.js
```

## Design

| | |
|---|---|
| Ink / logo | `#2A0000` |
| Details | cream `#FFEAA5`, rose `#DA8C8C`, mint `#CAE9CA`, signal `#E5482D` |
| Wordmark | Abril Fatface |
| Headlines | Instrument Serif |
| Text | Instrument Sans |
| Labels | DM Mono |

All colours are custom properties at the top of `styles.css`. The fonts are self-hosted in
`assets/fonts/` and licensed under the SIL Open Font License.

The app screens on the page are illustrative mockups with invented content.
