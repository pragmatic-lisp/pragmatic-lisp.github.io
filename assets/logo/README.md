# The pragmatic lisp logo

A lambda between two parentheses, with a guiding star beside its neck.
It grew out of a drawing by [arch2kx](https://github.com/arch2kx), who came up
with the lambda, the amber star and the parentheses.

| File | Use it for |
|---|---|
| `logo.svg` | the flat logo on dark backgrounds, at any size above 40 pixels |
| `logo-on-light.svg` | the same logo with a slate lambda, for light backgrounds |
| `logo-small.svg` | the logo with fewer pieces, for 40 pixels and below on dark backgrounds |
| `wordmark.svg`, `wordmark-on-light.svg` | the logo beside the name |
| `avatar.png` | the 3D logo from the front on a dark square, for profile pictures |
| `3d/logo.png` | the 3D version as a picture, 1400 pixels square on a transparent ground |
| `3d/logo-straight.png` | the same picture seen from the front, which stays clearer at small sizes |
| `3d/logo.usdz` | the 3D model for macOS and iOS, which Quick Look opens |
| `3d/logo.glb` | the 3D model for the web and most 3D programs |
| `3d/logo.py` | the script that draws the flat logos and the 3D versions |
| `wordmark.py` | the script that adds the name |

The colours are rust `#B64B28`, amber `#E19748`, ivory `#F4F1EA` and slate
`#3A414D`, on a dark ground of `#15181D`. The name is set in Inter SemiBold.

To draw everything again after changing an outline or a colour, run these from
the repository root. The 3D step needs Blender 5.2, and the name needs
`fonttools` and a copy of [Inter](https://rsms.me/inter).

```sh
python3 assets/logo/3d/logo.py
blender -b --factory-startup -P assets/logo/3d/logo.py
blender -b --factory-startup -P assets/logo/3d/logo.py -- --straight
python3 assets/logo/wordmark.py PATH/TO/Inter-SemiBold.otf
```

`avatar.png`, and the site's `favicon.svg`, `apple-touch-icon.png`,
`assets/hero.webp` and `assets/social.png`, are made from these files by hand.
The scripts don't update them.
