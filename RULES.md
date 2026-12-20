# Design rules / v1.0
- Canvas: 24 × 24, viewBox="0 0 24 24", nominal width and height 24.
- Outline: fill none, stroke currentColor, width 1.9, round caps and joins. Aim for a 2–22 centerline safe area; avoid clipping. Optical centering takes precedence over mathematical symmetry.
- Solid: currentColor, rounded silhouette where possible; use transparent evenodd cutouts for internal details. For abstract glyphs, use the existing rounded tile (x/y 1.5, size 21, radius 6), with glyph scaled 0.72 around center and a 2.5-unit knockout stroke before scaling. SVG luminance masks must use unique IDs when embedded inline. Do not use white paint for holes.
- Match the supplied reference: monochrome, soft geometry, no gradients, shadows, textures or lettering. Keep details readable at 16 px; simplify before adding detail. Avoid accidental tangencies and narrow gaps.
- Use standalone SVGs, no external resources, scripts or embedded raster images. File names lowercase kebab-case, identical across outline/ and solid/. Update manifest with name, paths and solidMode (silhouette or tile-knockout).
- QA: compare both variants side by side; test currentColor, transparency, clipping and small-size legibility in a browser. Structural validation is not visual validation. CairoSVG does not reliably render luminance masks; use a browser for authoritative mask previews.
