# Houdini and other apps

## Houdini: what it is and is not for
- **MetaHuman for Houdini** (Epic, Houdini 21+) imports the character and makes hair. It does **not** do clothing [E].
- No official Vellum → MetaHuman clothing pipeline exists. Houdini's jobs here are **prep** and **film-quality simulation**.
- **Houdini Engine for Unreal** v4.0.4 (Nov 2026) ships for UE 5.7/5.8 only; 5.9 means compiling it yourself [E]. On 5.9 use FBX/Alembic files.

### Job 1: fix an AI mesh
`File → Clean / Polydoctor (Correct Winding) → Fuse → Quad Remesh → UV → FBX`
- Closed double wall? Split by UV island and delete the inside, simulate the single layer, then **Point Deform** the thick original
  onto it. Double-sided cloth simulates slow and stiff [1, strong demo].
- Sim mesh: Remesh, or *Equalize Edges* 0.1 for even triangles [E].
- **Bridge to Unreal:** paint the Max Distance mask as vertex colour, export FBX; UE 5.8+ reads it with **VertexColorToAttribute** [E].
  Needs colours kept on import.

### Job 2: drape a garment on the body
Vellum Drape: pre-rolls and welds seams, runs at 1/5 speed. Then Vellum Post-Process to weld, and start a clean sim.

### Job 3: simulate a shot
`body animation → collider · garment → Vellum Cloth → Attach to Geometry (waist) → Vellum Solver`
| Setting | Start | Source |
|---|---|---|
| Substeps | **5** | [E] 1 is far too stretchy |
| Constraint iterations | 100–200 | [E] |
| Thickness | check it; default resets to 0.01 | [E] |
| Static friction | 0.5; raise if straps slide | [E] |
| Tangent stiffness | on, for skirts at the waist | [E] |
| Compression stiffness | low = smooth, high = crinkly | [E] |
| Collision passes | 10; post passes = layers + 2 | [E] |
| Pre-roll | start ~100 frames early, blend A-pose → first pose | [1] |
- **Hem narrower than the stride yanks on every step.** SideFX had to widen the skirt 1.25× [E].
- Whole outfit too wild: second Attach to Geometry on all points, stiffness 0, **velocity blend 0.7**, body has Point Velocity [1].
- Vellum stiffness depends on mesh density: change the mesh, retune. Presets do not transfer.

### Getting it into Unreal
| Method | Use for |
|---|---|
| Alembic → Geometry Cache | one film shot, best quality, big files |
| Labs Skinning Converter → FBX skeletal animation | one animation, lighter |
| Labs Vertex Animation Textures | looping flags and background cloth, not characters |
None react to gameplay. For a playable character use Chaos Cloth.

## CLO / Marvelous Designer
Best quality source of cloth. USD carries sim + render meshes and fabric data into a Cloth Asset. Free **CLO/MD LiveSync** plugin on Fab.
UE 5.8+: enable *ChaosClothAssetUsdDataflowNodes* and use the **v3** USDImport node; v2 no longer imports [E].
CLO's own export advice [E via Epic]: single object, weld; render mesh Thick, sim mesh Thin; cm scale; quads; never simulate the sim copy.

## Style3D Studio
Has an Unreal simulator plugin: send the MetaHuman out as an "obstacle", build the garment, send it back. Their own pages disagree on file format and do
not list Unreal versions. Check for 5.9 support before relying on it.

## Blender
- Weight transfer: Data Transfer modifier, Vertex Groups, **Nearest Face Interpolated**, press *Generate Data Layers*. The *Topology*
  mapping only works on identical meshes [E].
- The Robust Weight Transfer add-on is based on the weight-inpainting paper (SIGGRAPH Asia 2023); Epic's "Inpaint" option is the same idea by name.
- Blender cloth is for shaping; its simulation does not carry into Unreal.
- FBX in metres can give the Unreal root bone scale 100, making physics shapes 100× too big [1]. Export in centimetres.

## Maya / 3ds Max / Cinema 4D
Same roles as Blender: cleanup, skinning, FBX. No MetaHuman clothing advantage found.
