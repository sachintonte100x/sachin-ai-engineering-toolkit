# 3D web performance checklist

## Budgets (mobile-first)
| Item | Target |
|---|---|
| Hero model | ≤ 5 MB (ideal 1–3 MB) |
| Total 3D payload on first view | ≤ 8 MB |
| Triangles (hero) | 20k–150k |
| Draw calls | < 100 |
| Textures | ≤ 2048 px, WebP or KTX2 |
| Device pixel ratio | cap at 1.5–2 |
| LCP element | HTML text/image, not the canvas |

## Loading
- [ ] HTML content renders first; 3D loads after (dynamic import / `requestIdleCallback`)
- [ ] Models compressed (Draco or Meshopt) and cached (`Cache-Control: public, max-age=31536000, immutable` with hashed file names)
- [ ] Preload only the hero model; lazy-load others when their section nears the viewport
- [ ] Loading indicator does not block reading

## Rendering
- [ ] `frameloop="demand"` (R3F) or pause the loop when nothing moves / tab hidden / canvas off-screen
- [ ] Shadows baked into textures where possible; real-time shadows only for the hero
- [ ] Reuse geometries/materials; instancing for repeated objects (`InstancedMesh`)
- [ ] Post-processing used sparingly (bloom is expensive on mobile)
- [ ] Dispose geometries, materials and textures on unmount/navigation

## Accessibility & UX
- [ ] `prefers-reduced-motion` respected
- [ ] Canvas `aria-hidden="true"`; all information also in HTML
- [ ] Controls do not trap scroll on mobile (avoid full-page OrbitControls)
- [ ] Contrast of text over 3D backgrounds ≥ 4.5:1 (add overlay gradient)

## Test matrix
- Desktop Chrome, Safari, Firefox · Mid-range Android (Chrome) · iPhone (Safari)
- DevTools: CPU 4× slowdown + Fast 4G; Performance panel for long tasks; Memory panel for leaks
- Lighthouse mobile: Performance ≥ 80 for the 3D page; CLS < 0.1
