#!/usr/bin/env python3
"""st-3d-website: inspect a .glb / .gltf 3D model and say what to optimise before putting it on a website.

Reports: file size, meshes, primitives, vertices, triangles, materials, textures (count, format, bytes),
animations, nodes, extensions (Draco, meshopt, KTX2/Basis, WebP), and a performance verdict with
ready-to-run gltf-transform commands.

Standard library only.   Usage:  python glb_inspect.py model.glb [--json] [--budget-mb 5]
"""
from __future__ import annotations

import argparse
import json
import os
import struct
import sys

COMPONENTS = {"SCALAR": 1, "VEC2": 2, "VEC3": 3, "VEC4": 4, "MAT4": 16}


def load(path: str) -> tuple[dict, bytes | None]:
    with open(path, "rb") as fh:
        data = fh.read()
    if data[:4] == b"glTF":
        magic, version, length = struct.unpack_from("<4sII", data, 0)
        if version != 2:
            raise SystemExit(f"Unsupported glTF version {version}")
        offset, gltf, binary = 12, None, None
        while offset < len(data):
            clen, ctype = struct.unpack_from("<I4s", data, offset)
            chunk = data[offset + 8: offset + 8 + clen]
            if ctype == b"JSON":
                gltf = json.loads(chunk.decode("utf-8"))
            elif ctype == b"BIN\x00":
                binary = chunk
            offset += 8 + clen
        if gltf is None:
            raise SystemExit("No JSON chunk found")
        return gltf, binary
    return json.loads(data.decode("utf-8")), None


def analyse(path: str, budget_mb: float) -> dict:
    g, _ = load(path)
    size = os.path.getsize(path)
    acc = g.get("accessors", [])
    used = set(g.get("extensionsUsed", []))
    verts = tris = prims = 0
    for mesh in g.get("meshes", []):
        for p in mesh.get("primitives", []):
            prims += 1
            pos = p.get("attributes", {}).get("POSITION")
            if pos is not None and pos < len(acc):
                verts += acc[pos].get("count", 0)
            mode = p.get("mode", 4)
            if mode == 4:
                if p.get("indices") is not None and p["indices"] < len(acc):
                    tris += acc[p["indices"]].get("count", 0) // 3
                elif pos is not None and pos < len(acc):
                    tris += acc[pos].get("count", 0) // 3
    views = g.get("bufferViews", [])
    textures = []
    for img in g.get("images", []):
        nbytes = views[img["bufferView"]].get("byteLength", 0) if "bufferView" in img and img["bufferView"] < len(views) else None
        if nbytes is None and img.get("uri") and not img["uri"].startswith("data:"):
            ext = os.path.join(os.path.dirname(path), img["uri"])
            nbytes = os.path.getsize(ext) if os.path.exists(ext) else None
        textures.append({"name": img.get("name") or img.get("uri", "embedded"), "mime": img.get("mimeType") or os.path.splitext(img.get("uri", ""))[1],
                         "bytes": nbytes})
    tex_bytes = sum(t["bytes"] or 0 for t in textures)
    report = {
        "file": path, "size_mb": round(size / 1e6, 2), "generator": g.get("asset", {}).get("generator"),
        "meshes": len(g.get("meshes", [])), "primitives": prims, "vertices": verts, "triangles": tris,
        "materials": len(g.get("materials", [])), "textures": textures, "texture_mb": round(tex_bytes / 1e6, 2),
        "animations": len(g.get("animations", [])), "nodes": len(g.get("nodes", [])),
        "extensions": sorted(used),
        "compressed_geometry": bool(used & {"KHR_draco_mesh_compression", "EXT_meshopt_compression"}),
        "compressed_textures": bool(used & {"KHR_texture_basisu", "EXT_texture_webp", "EXT_texture_avif"}),
    }
    advice, verdict = [], "good"
    if report["size_mb"] > budget_mb:
        verdict = "too heavy"; advice.append(f"File is {report['size_mb']} MB; aim for under {budget_mb} MB for the hero model on mobile.")
    if tris > 300_000:
        verdict = "too heavy"; advice.append(f"{tris:,} triangles: simplify (e.g. --simplify) or bake detail into normal maps; hero models are usually 20k-150k.")
    if prims > 100:
        advice.append(f"{prims} primitives = many draw calls; join meshes that share a material (gltf-transform join).")
    if not report["compressed_geometry"] and tris > 20_000:
        advice.append("Geometry not compressed: use Draco or Meshopt.")
    if textures and not report["compressed_textures"]:
        advice.append("Textures are PNG/JPEG: convert to WebP or KTX2 and resize to 2048 px or smaller.")
    if report["texture_mb"] > 0.6 * max(report["size_mb"], 0.01) and report["size_mb"] > 2:
        advice.append("Textures make up most of the file: compress/resize them first.")
    if advice and verdict == "good":
        verdict = "optimise"
    report["verdict"] = verdict
    report["advice"] = advice
    report["commands"] = [
        f"npx @gltf-transform/cli inspect {os.path.basename(path)}",
        f"npx @gltf-transform/cli optimize {os.path.basename(path)} optimized.glb --compress draco --texture-compress webp --texture-size 2048",
        "# or Meshopt (smaller, needs MeshoptDecoder in three.js): --compress meshopt",
    ]
    return report


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("model"); ap.add_argument("--json", action="store_true"); ap.add_argument("--budget-mb", type=float, default=5.0)
    a = ap.parse_args(argv)
    r = analyse(a.model, a.budget_mb)
    if a.json:
        print(json.dumps(r, indent=2)); return 0
    print(f"{r['file']}: {r['size_mb']} MB · {r['meshes']} meshes / {r['primitives']} primitives · {r['vertices']:,} vertices · "
          f"{r['triangles']:,} triangles · {r['materials']} materials · {len(r['textures'])} textures ({r['texture_mb']} MB) · "
          f"{r['animations']} animations")
    print(f"Extensions: {', '.join(r['extensions']) or 'none'}")
    print(f"Verdict: {r['verdict'].upper()}")
    for x in r["advice"]:
        print(" -", x)
    print("Commands:"); [print("  ", c) for c in r["commands"]]
    return 0


if __name__ == "__main__":
    sys.exit(main())
