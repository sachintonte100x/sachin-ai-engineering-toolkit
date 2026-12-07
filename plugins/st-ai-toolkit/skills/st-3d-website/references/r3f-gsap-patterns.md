# React Three Fiber + drei + GSAP patterns

Check current package versions before installing; APIs below are stable across recent releases.

## Lazy, client-only canvas (Next.js)
```jsx
// app/page.jsx
import dynamic from "next/dynamic";
const Hero3D = dynamic(() => import("../components/Hero3D"), { ssr: false, loading: () => null });
export default function Page() {
  return (<main>
    <section className="hero"><h1>Your headline in real HTML</h1><p>Intro text</p></section>
    <Hero3D />
  </main>);
}
```

## Performant canvas defaults
```jsx
import { Canvas } from "@react-three/fiber";
import { Environment, useGLTF, Float, AdaptiveDpr, PerformanceMonitor } from "@react-three/drei";
import { Suspense, useState } from "react";

export default function Hero3D() {
  const [dpr, setDpr] = useState(1.5);
  return (
    <Canvas className="fixed inset-0 -z-10" dpr={dpr} camera={{ position: [0, 0, 6], fov: 45 }}
            gl={{ antialias: true, powerPreference: "high-performance" }}>
      <PerformanceMonitor onDecline={() => setDpr(1)} onIncline={() => setDpr(1.75)} />
      <AdaptiveDpr pixelated />
      <Suspense fallback={null}>
        <Environment preset="city" />
        <Float speed={1.5} rotationIntensity={0.6}><Model url="/models/hero.glb" /></Float>
      </Suspense>
    </Canvas>
  );
}
function Model({ url }) {
  const { scene } = useGLTF(url, true); // true = use Draco decoder from drei CDN
  return <primitive object={scene} />;
}
useGLTF.preload("/models/hero.glb");
```

## Scroll-driven animation with GSAP ScrollTrigger
```jsx
import gsap from "gsap";
import { ScrollTrigger } from "gsap/ScrollTrigger";
import { useGSAP } from "@gsap/react";
import { useRef } from "react";
gsap.registerPlugin(ScrollTrigger);

function ScrollModel() {
  const ref = useRef();
  useGSAP(() => {
    if (matchMedia("(prefers-reduced-motion: reduce)").matches) return;
    gsap.timeline({ scrollTrigger: { trigger: "#story", start: "top top", end: "bottom bottom", scrub: 1 } })
      .to(ref.current.rotation, { y: Math.PI * 2 })
      .to(ref.current.position, { x: -2 }, 0);
  });
  return <group ref={ref}><Model url="/models/hero.glb" /></group>;
}
```
(useGSAP must run inside a component rendered by the Canvas; refs point to three.js objects.)

## Spline embed (lazy)
```html
<script type="module" src="https://unpkg.com/@splinetool/viewer/build/spline-viewer.js"></script>
<spline-viewer loading-anim-type="spinner-small-dark" url="https://prod.spline.design/XXXX/scene.splinecode"></spline-viewer>
```
Load only on the page that needs it; give the container a fixed aspect ratio to avoid layout shift.

## Product viewer with AR
```html
<script type="module" src="https://ajax.googleapis.com/ajax/libs/model-viewer/4.0.0/model-viewer.min.js"></script>
<model-viewer src="chair.glb" ios-src="chair.usdz" alt="Oak chair, 3D view" ar camera-controls auto-rotate
              poster="chair.webp" loading="lazy" style="width:100%;aspect-ratio:1"></model-viewer>
```
(Check the current model-viewer version before use.)

## WordPress
- Put the build (`dist/`) in a child theme or small plugin; enqueue only on the template that uses it:
```php
add_action('wp_enqueue_scripts', function () {
  if (!is_page_template('page-3d.php')) return;
  wp_enqueue_script_module('st-hero3d', get_stylesheet_directory_uri() . '/3d/hero.js', [], '1.0.0');
});
```
- Upload GLB with an allowed MIME type (add `model/gltf-binary` via the `upload_mimes` filter) or host models on a CDN.
