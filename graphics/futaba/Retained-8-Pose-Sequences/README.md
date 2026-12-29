# Retained silhouette sequences

Active sequences: **02, 06, 07, 08, 12, 13, 17, 18**. The other 12 are excluded from this revised pack. The existing seven other selected sequences are unchanged from V2. Sequence 13 is the new vector rig.

## 13 · Floating

- `A.svg`, `B.svg`, `C.svg` are editable, standalone transparent SVGs. Every frame has the same named layers and stable path IDs.
- `A.png`, `B.png`, `C.png` are the 384×384 raster versions for drop-in compatibility with the other seven sequences.
- `rig-13.js` is the procedural animation rig, not a frame-morphing script. Its deterministic renderer can generate any in-between frame.
- `keyframes.json` documents the control values, bone lengths and seven persistent hair locks.
- `preview.html` is a self-contained interactive preview. Open the file in a browser, hover, scrub or select A/B/C. Joint guides are optional.
- `validation.json` records the numerical checks at 101 sampled poses and the raster bounds checks at 21 samples.
- The prior raster sequence is preserved in `prior-raster-reference/` for visual comparison, not part of the revised active sprites.

### Motion
A is an upright tucked float with both knees folded. B rotates clockwise and begins extending the same lead leg. C reclines further with that same leg fully raised and the trailing leg open. The same two arms maintain their roles: reaching toward the floating laptop and counterbalancing. The same elbow and knee signs are preserved.

The seven hair locks have fixed roots in head space and matching cubic outline topology across the entire animation. Their swept direction rotates smoothly from right, through downward-right, to beneath the reclining figure. Their projected lengths and curvature are intentionally flexible.

The laptop consists of a screen plane, one keyboard plane and a common hinge. The hinge retains a 100° clamshell opening. The orientation is calculated in 3D from the glasses/face position while keeping the device visually readable. The screen is never turned away from the face; the worst sampled viewing angle is approximately 44° from its normal. There are no screen or keyboard white details. Only the glasses are white.

### Claude integration

Load/import `rig-13.js`, then mount `Silhouette13.svg(0)` in a container. For each animation tick, call `Silhouette13.updateElement(svgElement, progress)`; progress is 0–1. This updates existing geometry attributes without replacing the named SVG layers. Use the same progress backwards to reverse. In Node, `require('./rig-13.js')` gives the same API. The interpolator already eases at start and end with a continuous tangent at B; using a linear time-progress ramp is recommended.

Do not interpolate whole silhouettes as a single raw path or bitmap. Do not regenerate individual hair locks. Change numeric controls in `KEYFRAMES` if you need to adjust motion. The mounted rig has a constant viewBox of 640×640 and a fixed outer padding transform.

The other seven sequences are raster-only. They have not yet been converted to articulated vectors. The vector art is an original redrawing from the earlier custom silhouette, not an official character sprite.

## Atlas
The transparent atlas has 6 columns × 4 rows. Left bank top-to-bottom: 02, 06, 07, 08. Right bank: 12, 13, 17, 18. Each sequence's three columns are A, B, C. See manifest.json.
