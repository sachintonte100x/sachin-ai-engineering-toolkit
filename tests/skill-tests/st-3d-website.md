# Scenarios: st-3d-website

## Should trigger
1. "Build a 3D portfolio website for my personal brand."
2. "My Three.js site is slow on phones. Fix it."
3. "Add a rotating 3D product viewer with AR to my WooCommerce product page."

## Should not trigger
1. "Make a normal WordPress blog."
2. "Explain what WebGL means."

## Expected behaviour
- [ ] Keeps real HTML content for SEO and accessibility; canvas aria-hidden.
- [ ] Inspects every model with glb_inspect.py and optimises with gltf-transform.
- [ ] Respects prefers-reduced-motion and provides a WebGL fallback.
- [ ] Tests on mobile throttling; reports payload, LCP and FPS.

## Offline check
Unit test builds a tiny GLB and checks glb_inspect.py counts triangles and gives a verdict.

## Results
| Date | Claude Code version | Model | Result | Notes |
|---|---|---|---|---|
