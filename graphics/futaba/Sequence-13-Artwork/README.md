# 13 — Floating laptop (art-directed vector keyframes)

## Active sequence

Use the SVG files in the root in lexical/index order:

| Index | Pose |
|---|---|
| 00 | A: original upright tuck |
| 01 | First leg-extension breakdown |
| 02 | Midpoint: lead leg leftward, torso leaning further |
| 03 | Late A→B: raised lead leg, reclining torso |
| 04 | B: original reclined anchor |
| 05 | Early B→C: rearward roll, trailing leg opens |
| 06 | Late B→C: hair sweeps below the body |
| 07 | C: original fully reclined anchor |

Each file is a real SVG with independent editable paths, not an embedded bitmap and not the earlier fixed-length geometric puppet. ViewBox is 384×384; output uses only pure red and white lens shapes and transparent background. The A/B/C anchor PNGs are preserved in reference-pngs/. Their vector outlines are closely traced, not redrawn as stick joints. Five new breakdown drawings are included to guide intermediate poses.

## Layers

There are 21 named layers in every SVG: three hair sections, lead/trailing thighs/shins/boots, reach/free upper arms/forearms/hands, torso, head, two glasses lenses, laptop screen and keyboard deck.

The similarly named layers track semantic limb identity rather than matching pixel geometry. Layer silhouettes have overlap at joints to prevent antialiasing seams. Layer-map.png is a diagnostic colour-coded view of those regions, **not** final art. Flat-outlines contains independently traced single-silhouette fallback files. Pose-sheet.png shows all eight final silhouettes, row-major.

## Animation handoff for Claude

Treat 00, 04 and 07 as locked visual anchors. Take the authored intermediate shapes as artistic guidance; use mesh distortion, local contour deformation, or artist-directed resampling of paths for in-betweens rather than rigid rotation at a fixed bone length. The same lead leg opens progressively, then points up-left; the trailing leg unfolds towards the lower-left. The reach hand remains under the laptop. Hair trails along the body rotation from right to below the figure. The laptop screen and deck are separate paths, share a hinge edge visually, and should be rotated together as one prop with the screen aimed roughly toward the face.

Do not directly interpolate raw SVG path command indices: paths are independently traced and have different segment counts. The semantic sections are reconstructed from the visible silhouettes; the concealed/occluded anatomy is not a complete underlying character rig. If a part emerges from behind another, synthesize that hidden contour or use the adjacent authored keyframe; don't stretch a visible cut seam into the exterior. A short raster crossfade only for very occluded hair intersections may help, but silhouette edges should otherwise be morphed/deformed.

manifest.json includes the view box, ordering, semantic layer names, annotated joint/section landmarks and silhouette overlap checks. The rendered layered paths achieved about 97.8–98.5% alpha-mask agreement with their cleaned reference drawings. No animation is baked or included: this is editable source artwork for Claude.
