# Generation and Blender cleanup

## Reference image
- Start from a render of the actual MetaHuman in A-pose, grey material, flat frontal light. This fixes proportion and pose
  up front and removes most fitting work. (Stefan 3D AI, Maris Freimanis, Reallusion, Cinematography Database)
- Use an image editor model to dress it, then a second pass to extract garments. Expect several tries: early results usually
  still show mannequin or skin, which becomes geometry.
- "The less complex it is, the less likely it screws up." Leave straps, buttons and trim to textures or separate meshes.
- Improve one thing per prompt. Very long first prompts caused errors. (aschno)

Extraction prompt to start from:
> Product shot of only the [garment], empty and hollow as if worn by an invisible person. Open neckline, open sleeves, open hem,
> inside fabric visible. A-pose shape, arms 45 degrees. No mannequin, no body, no head, no hands. Plain white background,
> flat even light, no shadow. Front view.

Repeat for left, back, right and use multi-view.

## Tripo
| Setting | Value | Reason |
|---|---|---|
| Mode | **Smart Mesh P2** | keeps openings; topology suits weight transfer. P1 = faster, lower poly |
| Faces | P2 in quads: start 2,500–7,000, and regenerate at another count if loops look wrong [1]. Otherwise 5k to 25k | enough for a garment; detail goes in the normal map |
| HD v3.1 | only for detail to bake down | up to 1–2M polys and **sealed the skirt's waist and hem** in testing |
| Texture | 4K PBR | |
| Export | FBX | OBJ caused orientation problems in UE |

Smart Mesh can leave surface artifacts. One creator had an agent repair it over Blender MCP: 32 min to a clean 200k mesh,
then retopo to 50k tris.

## Meshy
- Pose: custom, estimated from the MetaHuman screenshot. Not exact, but saves sculpting.
- Regenerate until no hands/head appear; it takes a few tries. Auto Split can separate body from clothing.
- Remesh: 30k for distance/background, 100k for closer. Triangles are fine for Unreal.
- UE 5.9: Meshy's Unreal Canvas extension generates inside the editor (github.com/meshy-dev/meshy-unreal-canvas-extension).
- Agents: hosted MCP `https://mcp.meshy.ai/mcp`. Tripo Studio MCP: `https://msapi.tripo3d.ai/mcp`. Both sign in by browser.

## Blender cleanup order
1. Import the MetaHuman FBX and garment. Match height, then neckline, then shoulders. Ctrl+A all transforms.
2. Merge by Distance; delete loose geometry; delete leftover body, hands, head.
3. Openings: if sealed, delete the cap faces at neck, cuffs, waist, hem.
4. Remove inner duplicate walls. AI garments are often a closed shell; keep the outside, add thickness later (Solidify).
5. Recalculate normals outside.
6. Retopo/decimate. Render mesh ≤50k tris for one garment (another creator's range: 50–150k).
7. Fit: Sculpt → Elastic Grab, mirror X, big radius first. Check front, side, top. Leave a few mm of air at armpit and crotch.
8. If layers: fit inner to body, outer to inner. Cut away anything never seen (shirt under coat, trousers inside boots).
9. Split large outfits into pieces; combined ones have crashed Unreal.

## Design rules that decide whether it will move well [E]
- **Hem wider than the stride.** Widen before simulating.
- Leave visible gaps: arm–chest, lapel–shoulder, belt–jacket (Epic's CLO guide used 5 mm at the belt, 15 mm at the lapel).
- Model belts and ribbons straight; let physics bend them.
- Few hard decorations. Studs and gems warp.
- Flowing AI pieces usually come out folded or double-walled: use them as reference and rebuild.

## Wrap trick for a messy but good-looking mesh [1]
Instead of retopologizing, wrap a clean mesh you have the rights to ("donor") onto the AI mesh, then bake the AI detail onto it.
Shown on faces and bodies with Claude + Blender. For clothes, only try it on fitted pieces (my inference); donor seams stay visible.

## Body tips [E, CLO/Epic talk, Unreal Fest Tokyo, 2026-12-02]
- UE 5.8+ can turn **any** body into a MetaHuman: Import tile → Custom Mesh → Mesh to MetaHuman. Topology no longer has to match.
- The default tank top can be switched off in the materials.
- One size is often enough for simple clothes. Full range: at least two, one feminine and one muscular, each with its own Cloth Asset.

## Sim mesh (route B only)
- Duplicate the skirt/dress, outside surface only, no thickness, no buttons.
- **Weld all seams.** Separate front/back panels simulate apart and split at the seam. (Pixel Prof)
- Even quads. Budget [E]: 200–600 vertices for games, ~10,000 triangles for a high-end hero.
- Same position, scale and origin as the render mesh.

## Export
FBX, selected objects, mesh only, Apply Transform, Smoothing = Face, Add Leaf Bones off, no animation.
