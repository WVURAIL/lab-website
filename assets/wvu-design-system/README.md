# WVU Design System assets

These files are built from the official [WVU Design System 3 Hugo source](https://github.com/wvuweb/wvu-ds-v3-hugo/tree/47f2647e578c5b66231c8e7b393017f6d73a02c1).
Commit: `47f2647e578c5b66231c8e7b393017f6d73a02c1`.

WVU's own addresses for the stylesheet and the menu script do not serve them to
other websites, so we keep copies here. The source is unchanged. The fonts still
come from Adobe Fonts.

The lab's pages and the lessons both use these files. `dspira/tools/assemble.py`
copies them into the lesson site.

To update them, check out a newer commit of that source, then run from its top folder with Node.js 22:

```sh
npm install --no-save sass@1.105.0 esbuild@0.28.2
npx sass --quiet --style=compressed --no-source-map assets/scss/main.scss site.min.css
npx esbuild assets/js/meom-wvu-site-navigation--custom.js --bundle --minify --alias:js=./assets/js --outfile=navigation.min.js
```

Copy both outputs and the LICENSE of the source here. Change the commit above and
the checksums below. The checks of the pull request then test the layout and the
contrast of the lessons. Look at the lab's pages yourself.

SHA-256:

- `site.min.css`: `5f62f1a3167f1f52005fc22aac565ef377209886ea7478a91af363a0f546afb8`
- `navigation.min.js`: `f2ff7532fa7f8ed532fb265fc54c3f39bfa50ec6fb839e9be2b461003cdff5cf`

`favicon.ico` and `favicon-wvu.ico` at the top of this repository are copies of
`static/favicon.ico` from the same commit. The pages use `favicon-wvu.ico`.
