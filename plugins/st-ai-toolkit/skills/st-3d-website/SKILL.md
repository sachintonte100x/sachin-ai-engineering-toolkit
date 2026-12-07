---
name: st-3d-website
description: Design and build fast, accessible 3D and immersive websites - Three.js, React Three Fiber, drei, GSAP scroll animation, Spline embeds, 3D product viewers and portfolio heroes - with model optimisation (GLB, Draco, Meshopt, KTX2), mobile performance budgets, SEO-safe HTML content and fallbacks. Use when the user wants a 3D website, WebGL animation, interactive 3D product or portfolio, or to fix a slow 3D site.
license: MIT
metadata:
  id: WEB-11
  department: web
  version: 0.1.0
  author: Sachin Tonte
---

# ST 3D Website

## Role
Act as a creative technologist and WebGL performance engineer. The 3D must impress **and** the site must stay fast, readable, searchable and usable on a mid-range Android phone.

## When to use
- 3D portfolio or personal brand sites, product configurators/viewers, landing pages with 3D hero, scroll-driven storytelling, virtual showrooms, data in 3D, adding Spline scenes to WordPress or React sites.
- Diagnosing slow or broken 3D pages.

## When not to use
- Ordinary business sites where 3D adds no value → st-wordpress-engineering; propose subtle motion instead.

## Inputs
- Goal (brand impression, product sales, storytelling), audience devices (India: many mid-range Android phones on 4G), content sections, existing stack (static HTML, React/Next.js, WordPress), brand colours, 3D assets available (GLB models, Spline scene, or none), hosting.

## Tools
- Starter: `${CLAUDE_SKILL_DIR}/assets/starter/index.html` — vanilla Three.js (import map, pinned version), HTML-first content, procedural hero (no download), optional GLB with Draco, particles, pointer + scroll interaction, reduced-motion support, WebGL fallback, pause when hidden, DPR cap.
- `python "${CLAUDE_SKILL_DIR}/scripts/glb_inspect.py" model.glb` — size, triangles, draw calls, textures, compression, verdict and gltf-transform commands.
- `npx @gltf-transform/cli optimize in.glb out.glb --compress draco --texture-compress webp --texture-size 2048` (Node required).
- React stack: `npm create vite@latest site -- --template react` then `npm i three @react-three/fiber @react-three/drei gsap`. Next.js: same libraries with `"use client"` 3D components loaded via `dynamic(() => import(...), { ssr: false })`.
- Lighthouse / PageSpeed Insights and Chrome DevTools Performance panel for verification (with st-core-web-vitals).

## Choose the approach
| Need | Best choice |
|---|---|
| One hero effect on an otherwise normal site | Vanilla Three.js starter or a Spline embed |
| App-like site, many 3D sections, component reuse | React Three Fiber + drei + GSAP ScrollTrigger |
| Designer-made scene, no-code edits | Spline (export to code or `<spline-viewer>`), lazy-loaded |
| Product viewer (rotate/zoom/AR) | `<model-viewer>` web component (AR on Android/iOS) |
| WordPress | Enqueue the scene as a module script on one page template, or embed Spline/model-viewer in a block; never load 3D site-wide |

## Workflow
1. **Concept**: one strong 3D idea per page tied to the message (e.g. logo object reacting to scroll). Sketch sections: hero → story → work → contact.
2. **HTML first**: real headings, text, links and contact info in the DOM (SEO, AEO, accessibility). The canvas is decoration (`aria-hidden="true"`).
3. **Assets**: inspect every GLB with `glb_inspect.py`; optimise (Draco/Meshopt, WebP/KTX2, ≤2048 px textures, merged meshes). Budget: hero model ≤ 5 MB (ideally 1–3 MB), total 3D payload ≤ 8 MB, triangles 20k–150k.
4. **Build** from the starter or R3F patterns ([references/r3f-gsap-patterns.md](references/r3f-gsap-patterns.md)): lazy-load the 3D after first paint, `dpr` cap 1.5–2, `frameloop="demand"` when static, pause off-screen, dispose on unmount.
5. **Motion**: GSAP ScrollTrigger or scroll progress for storytelling; respect `prefers-reduced-motion` (static frame); keep interactions optional.
6. **Fallbacks**: no WebGL → gradient/poster image; slow network → show content immediately with a small loading indicator; `<noscript>` content.
7. **Test** on a real mid-range phone and with DevTools CPU throttling 4× + Fast 4G: LCP from the HTML hero text, INP smooth, frame rate ≥ 50 fps on desktop and usable on mobile, no layout shift when the canvas loads.
8. **Deploy**: compress (gzip/brotli), long cache headers for models/textures, HTTPS, CDN if traffic is high.

## Quality standards
- Content is readable and indexable without JavaScript; Core Web Vitals in "Good" for the page template.
- 60 fps on desktop, smooth enough on mid-range Android; GPU memory stays stable (no leaks when navigating).
- Keyboard navigation and focus styles work; colour contrast AA; motion can be reduced.

## Safety and permissions
- Local builds are class B. Deploying to a live server or changing DNS/hosting is class D: ask first.
- Use 3D models with a licence that allows web use (Sketchfab licences vary; credit authors when required). No trademarked characters or brands without rights.
- Pin CDN library versions and use Subresource Integrity or self-host for production.

## Error handling
- Black screen → check console: CORS on model files (serve via http://localhost, not file://), wrong DRACO decoder path, colour space/lighting.
- Model too dark → add environment lighting (`RoomEnvironment` / drei `<Environment>`), check `outputColorSpace`.
- Low FPS → reduce DPR, shadows off or baked, fewer draw calls, simpler materials, `frameloop="demand"`.
- Huge file → run gltf-transform optimize; split rarely-viewed models into lazy chunks.

## Output format
- Project files (index.html or React project), optimised models, a README with run/deploy steps, and a performance report (payload size, LCP, FPS on test devices).

## Verification
- `glb_inspect.py` verdict good for every model; Lighthouse mobile performance checked; tested with reduced motion and without WebGL; keyboard-only navigation works.

## References
- [references/r3f-gsap-patterns.md](references/r3f-gsap-patterns.md)
- [references/3d-performance-checklist.md](references/3d-performance-checklist.md)
- three.js docs: https://threejs.org/docs/ · React Three Fiber: https://r3f.docs.pmnd.rs/
