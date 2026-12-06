# DAEDALUS identity suite

Ten native SVG designs, manually reconstructed from the simplified concept artwork (Mneme added from its own standalone pack). Each theme contains transparent standalone icons (120 x 120 viewBox), vertical logo lockups, a full suite board (5 x 2), and PNG previews (including 64 px icons). The geometry is shared across themes. Hollow nodes use the theme's background colour; use them on the intended background. Typography remains editable and uses DejaVu Sans ExtraLight (DejaVu Sans Light family); install it locally for the intended appearance. Font files are not included.

Regenerate all SVGs with Python 3, no dependencies:

```sh
python3 generate.py
```

Edit `THEMES` for colours, `mark()` for geometry, and `lockup()` for typography and layout. PNG previews are optional rendered outputs, not inputs to the SVGs.
