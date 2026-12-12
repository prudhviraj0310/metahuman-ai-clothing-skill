# Unreal recipes (UE 5.8 / 5.9)

## Versions: what changed
| | 5.6 | 5.7 | 5.8 and 5.9 |
|---|---|---|---|
| Cloth editor | Panel editor | Panel editor, Dataflow optional | **Dataflow editor is the default; Panel editor deprecated** [E] |
| Body mesh | Character menu → Export Combined Skel Mesh | "Export Outfit Body Skel Mesh" [1] | Export tile → Geometry Export → untick head and body, tick **Full Body Skeletal Mesh** [1] |
| USD import | v2 node | v2 | **v3** node, plugin ChaosClothAssetUsdDataflowNodes [E] |
| Gradient paint | Shift-click ends + Enter | missing in Dataflow | Collection Bounds → Linear Gradient From Box Sampler → Sampler To Attribute → Weight Map [E] |

So a video that says "right-click → Open in Dataflow Editor" is pre-5.8 advice; double-click works now.
Outfit Assets are still **Beta** in 5.8 [E].
5.9 cloth changes [E]: rebuilding a Cloth Asset refreshes meshes using it; Inpaint no longer errors on missing weights; outfits no longer
vanish from stale bounds; a utility Blueprint can make clothing data from a Cloth Asset. No new MetaHuman clothing workflow listed.

## Setup (once)
- Launcher → engine ▾ → Options → **MetaHuman Creator Core Data**.
- Plugins: **MetaHuman Creator** (pulls in the cloth plugins). For cloth alone in 5.8+: *ChaosClothAssetEditorCore*; add
  *ChaosClothAssetUsdDataflowNodes* for USD. Plain *ChaosClothAssetEditor* is deprecated.
- Free practice assets from Epic on Fab: MetaHuman Techwear Outfit; Clothing Construction Presets (4 bodies with FBX).
  MetaHuman Fashion Kit: a body preset, catwalk motion and studio lighting, UE 5.7+.

## Route A — resizable outfit (fitted, no physics)
1. Import FBX as **static mesh**, one combined mesh.
2. Right-click → Physics → **Cloth Asset**, empty Dataflow → `CA_x`.
```
StaticMeshImport (Import Sim OFF, Import Render ON)
  → TransferSkinWeights (Target = Render; source = full-body mesh; method below)
  → ClothAssetTerminal LOD0   (Remove Option Pin for unused LODs)
```
   Method: Epic's MetaHuman FBX page says *Closest Point on Surface*; Epic's cloth guide says *Inpaint Weights* for body → garment.
   Use Closest Point for skin-tight, Inpaint for anything looser.
   LODs: Remesh nodes at 50 / 30 / 10 % render. MetaHuman expects four body LODs.
3. Physics → **Outfit Asset** → Resizable Outfit → `OA_x`. Manual evaluation. Variable Overrides → Sized Outfit Source + →
   Source Asset = CA_x, Source Body = full-body mesh. Interpolation points 1500; raise for a tighter fit, slower [E].
4. Evaluate CA_x, then OA_x. Save both. (⋯ → Force Graph Re-evaluation if it looks stale.)
5. Drag OA_x **once** into MetaHuman Creator → Hair & Clothing → Outfit Clothing. This makes `WI_x`.
6. WI_x: Pipeline = MetaHuman Outfit Pipeline; Editor Pipeline → Outfit → **Body Hidden Face Map** (white shows, black hides).
   The head cannot be masked [E].
7. From now on drag **WI_x**. Press Wear. Rig. Assemble at **UE Optimized High** if Medium stretches sleeves [1].

Limits [E]: one sim mesh at most (two gives spikes, 5.6); no custom skinning, control rig or rigid-body anim nodes; no resizing at runtime.

**Armpit / crotch fix** [E]: `PaintWeightMap (RenderVertices) → SetSkinningSelection (Relax) → TransferSkinWeights`. Start at 0.5.
Others: Prune, Hammer, Clamp, Normalize. The mesh **must be merged**, or Relax splits the seams.
Or add an **Inpaint mask** on armpits, groin and loose hems.

## Route B — dress with real physics (one body)
1. Import `SM_Dress_R` (render) and `SM_Dress_S` (sim) as static meshes.
2. Make the skirt Physics Asset: see `cloth-physics.md`.
3. Cloth Asset graph:
```
StaticMeshImport R (Sim OFF, Render ON) ┐
StaticMeshImport S (Sim ON, Render OFF) ┴→ MergeClothCollections
 → TransferSkinWeights  (full-body mesh, Inpaint)
 → Proxy Deformer       (only if parts stick together)
 → SetPhysicsAsset → SimulationCollisionConfig
 → WeightMap named MaxDistance (3D Sim) → SimulationMaxDistanceConfig
 → Long Range Attachment config   (must come after Max Distance)
 → Stretch / Bend / Mass configs, then Anim Drive, Damping, Velocity Scale, Aerodynamics
 → Remesh (LODs, always after weight maps)
 → SimulationSolverConfig → ClothAssetTerminal
```
   Slow nodes early, tweak nodes late: each edit only recomputes what follows. Remeshing **before** a weight map breaks the map [E].
   Quicker start: a "Cloth" template in the picker, then swap the meshes.
4. MetaHuman Blueprint → select **Body** → Add → **Chaos Cloth Component** → CA_Dress. Must be a child of Body.
5. Hide body parts under the dress, then Simulate / Play. It does not simulate in the MetaHuman Creator window [1].

## Route B+ — resized dress that keeps physics [E, Epic staff, forum, 2026-08-05, UE 5.8]
MetaHuman Creator strips the sim mesh, so resize outside it:
1. OA_Base from **Resizable Outfit**, using your cloth asset and base body.
2. OA_NewBody from **Resizing Graph**. Details: *Resizable Outfit* = OA_Base, *Target Body* = new body mesh, **Strip Sim Mesh = false**.
3. In the Blueprint: Chaos Cloth Component → OA_NewBody. One such asset per body shape.
Assigning OA_Base straight to a component does not resize. Baking with *ApplyResizing* corrupted the deformation for the person asking.

## Layers
Outfits do not push each other apart or tuck in [E]. Make shirt + jacket + skirt **together** as one set. There are no clothing slots: every
item stays on until you take it off. Only one item's body mask seems to apply [1], so paint the whole outfit's hidden skin into one mask.

## Other ways to keep physics after assembly
- 5.7+: open the assembled garment's skeletal mesh → Clothing window → Add Clothing → CA_x → right-click section → Apply Clothing Data [E].
  Vertex order must match. 5.9 can create the clothing data from a utility Blueprint.
- Paid third-party plugin: Liminal "MetaHuman Cloth Assembly" (5.8) automates this. Not reviewed.

## Route C — rigid pieces
Convert static → skeletal (Use Existing Skeletal Mesh = full body) → Edit Weights → flood-select → 100 % one bone. Child of Body.

## Route D — cached dress for film [E, same Tokyo talk]
1. Free **MetaHuman Fashion Starter Kit**: runway scene and walk. Swap in your MetaHuman (assembled as UE Cine).
2. Make one animation that blends A-pose → walk. Send it to CLO/Marvelous with the LiveSync plugin.
3. Dress the avatar in the A-pose, simulation quality *Stable for animation*, record.
4. In Unreal, LiveSync → *Include Garment Simulation Data* + *Include Cache Animation* → Update. Put both in one Sequence.
5. Body and dress out of step: mute the face and body control rigs.

## Port to another character
Duplicate CA_x; swap the body in TransferSkinWeights and the Physics Asset.

## Package for Fab
Window → MetaHuman Manager → Outfits → Verify → Package (.mhpkg). The strict folder rules of 5.6–5.7 are gone [E].
