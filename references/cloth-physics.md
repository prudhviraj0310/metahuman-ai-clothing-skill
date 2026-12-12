# Making cloth move like cloth (Chaos Cloth)

Main sources [E]: Epic, *Chaos Cloth Demystified* (Feb 2026); Epic's 5.6, 5.7 and 5.8 cloth updates; Unreal Fest talks *Chaos Cloth for AAA
Games* (Orlando 2025, the Witcher 4 demo cloak) and *Optimized MetaHumans and Cloth Workflows in Talisman* (2026).

## How it works
Sim mesh + character skinning = **Anim mesh** (where cloth would be with no physics). Physics moves it into the **Phys mesh**.
The render mesh is wrapped onto the Phys mesh. So bad skinning ruins physics, and a bad sim/render match ruins the picture.

## Sim mesh budget
| Use | Size |
|---|---|
| Phone | ~200 vertices (~1 ms) |
| Game | **200–600 vertices, ~350 is the sweet spot** (0.5–1 ms on PS5); under 1,000 triangles |
| Hero, real time, high end | ~10,000 triangles |
| Cached film | higher |
Cloth can only bend **along edges**, so at game size the edge layout *is* the drape. Use quads and mind the diagonals.
Extend the sim mesh to the outermost edge of any trim or fur, or the trim pops.
Remove pockets, zips, buttons. Delete parts that will not move. Keep enough quads in big folds and lapels.
In Epic's Talisman project a 90,000-vertex render mesh looked worse than a lighter one.

## Tune in this order
1. **Skinning.** Physics off. If it tears here, fix weights first.
2. **Max Distance** = how far each point may drift. Map blends Low→High. Black (0) = pinned. Waist black, hem white, soft blend.
   Use **one** continuous pinned zone per mesh; to calm another zone paint 0.01 or use Anim Drive.
   Start: 5–6 cm subtle A-line [1]; 20–40 cm full skirt (my estimate, tune it).
3. **Long Range Attachment.** Wire Max Distance's *Kinematic Vertices 3D* into its *Fixed End Set*. Stops sagging at low quality.
   Turn on geodesic tethers. Needs clean quads. Not needed at high substeps.
4. **Collision.** See below.
5. **Anim Drive** if it is too wild: pulls cloth to the animation. Not linear: 0.25 is about halfway.
6. **Fabric** (table).
7. **Wind, damping, velocity.**

## Fabric
| Fabric | Mass | Stretch stiffness | Bend stiffness | Buckling ratio |
|---|---|---|---|---|
| Silk, satin | low | high | low | high |
| Cotton | medium | high | low | medium |
| Wool, leather | high | medium | medium | low |
- Solver: **PBD** at game size (simple 0–1 stiffness), **XPBD** for dense film cloth. XPBD bend ≈ 0.1–1, stretch ≈ hundreds to thousands.
- *Use 3D Rest Lengths*: on for AI or Blender meshes. Off only for real sewing patterns from CLO/Marvelous.
- Use Density for mass. Heavier cloth needs stiffer stretch and bend.
- Folds that stay (hood, pleats) = *Hinge Angle* bending **plus the Area constraint**. Softer, cheaper (cloak, skirt) = *Face Spring*.

## Quality
Substeps = accuracy over time, fixes fast-motion clipping and stretch, expensive. Iterations = accuracy within a step, cheaper.
Below ~2 substeps rely on long-range attachment and Anim Drive.
Start at **1 substep, 1 iteration**; Epic shipped a long cloak with swords and a horse at **2 and 2**. Missed collisions → add substeps.
More substeps also remove hidden damping, so cloth gets livelier; add iterations instead if that looks wild.

## Collision for a skirt
1. Physics Asset with **tapered capsules** on thighs, calves, pelvis. UE 5.8 added **Width**, turning one capsule into a wide slab:
   cheap, and ideal for thighs under a skirt.
2. Still clipping: right-click in the Physics Asset → **Generate Skinned Triangle Mesh**, from about LOD 2. Accurate, slower.
   Enable it in SimulationCollisionConfig.
3. Collision thickness can be painted as a map (5.8+).
4. Legs still show on fast moves: raise substeps, enable CCD, or Velocity Scale below.
   Keep to rounded shapes; corners snag. Capsules also have a one-sided option that stops cloth wrapping round the back.
5. Cheap anti-collapse: cloth-to-cloth springs that push only when squeezed. Repulsion spheres are cheap but cannot untangle.
6. Layers: gap in the model → cloth-to-cloth constraint with *Tetrahedral Repulsion* → self-collision layers (most expensive).
   Meshes that must collide have to be in the **same** Cloth Asset.

## Movement
- **Outer drag** down = wind presses cloth less into the body, less clipping.
- **Damping** up = heavier and calmer; too much = underwater. Use *Reference Bone Space* (5.7+).
- **Velocity Scale** = how much running reaches the cloth. Lower or clamp it for sprints, stops, teleports.
  5.8: Fictitious Forces Model = *Full Scale* is Epic's recommended mode for spins.
- **SimulationResolveExtremeDeformationConfig** resets cloth that explodes. Last resort.
- Sleeves or cuffs popping where physics begins: **Skinning Blend** node after a Proxy Deformer.

## When one setting does not fit every move (Witcher 4 method)
- A Blueprint function reads speed and state, then sets cloth values through the **cloth interactor**. Blend between values or it pops.
- Prefer velocity **clamps** to scale: a clamp leaves walking alone and only caps sprints. Set per axis: more forward and up/down
  swings the cloth back off the feet.
- Pose or rig the garment's base animation. Max Distance, Anim Drive, backstop and reset all follow it, so this is how you art-direct.
- Swap Max Distance maps at runtime (hood up / hood down).
- Add extra colliders only while needed (Add Collision Source).
- Cutscenes: pose the character *before* the cut; fire cloth commands from event tracks; try Teleport, then Reset, then damping at 1 for
  one frame.

## Looking real (not only moving)
Material shading model **Cloth**, *Used with Clothing* ticked, two-sided, rough (~0.7–1), low specular, fine weave normal tiled over the
baked normal. Separate materials for fabric and metal. If buttons or trim bend, remove them from the sim mesh.

## Film renders
Cloth jitters with temporal samples in Movie Render Queue. Record it first: Chaos Cache Manager, then set cache mode from
*Record* to playback. Or simulate in Houdini.
