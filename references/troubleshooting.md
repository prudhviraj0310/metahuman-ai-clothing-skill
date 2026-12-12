# Symptom → cause → fix

First split it: physics off / sim mesh only / render mesh. See the debug rule in SKILL.md.

| Symptom | Cause | Fix |
|---|---|---|
| Cloth never moves | Max Distance map not connected or misnamed, so everything reads Low [E] | wire it; check the name |
| No physics after Assemble | MetaHuman Creator strips the sim mesh [E] | route B or B+ |
| Skirt yanks on each step | hem narrower than stride [E] | widen the pattern, or shorten the stride |
| Skirt stretches between legs | body weights copied to a skirt | route B |
| Legs poke through | capsules too thin, or too few substeps | wide tapered capsules, then skinned triangle mesh; substeps; CCD |
| Invisible wall behind skirt | backstop on loose cloth [E] | raise backstop distance or remove |
| Sagging, rubbery | unconverged | long-range attachment, more iterations, fewer sim verts |
| Goes wild on sprint / stop | body speed passed to cloth | Velocity Scale clamps; Reference Bone damping |
| Looks underwater | damping too high | lower it |
| Rips at the side seam | sim mesh not welded [E] | weld |
| Spikes while simulating | render and sim mesh misaligned, or pieces too close [E] | realign, add gaps, Proxy Deformer |
| Belt glued to jacket | wrap picked the wrong surface [E] | gap, or Proxy Deformer pairs |
| Buttons / buckle bend | driven by soft sim [E] | keep out of sim mesh; weld a rigid triangle; Proxy Deformer |
| Sim-mesh facets visible | render mesh too dense [E] | fewer render verts, or finer sim |
| Pops out where physics starts | hard blend [E] | Skinning Blend node |
| Spikes in a resized outfit | several sim meshes [E] | render meshes only, one sim mesh |
| Skin pokes through | body still drawn | Body Hidden Face Map; Vertex Sculpt |
| Skin pokes through only when several items are worn | only one mask applies [1] | merge the masks into one image |
| Armpit tearing | weights bleeding | Relax map or Inpaint mask; more clearance |
| Holes after Relax | unwelded mesh [E] | merge by distance |
| Vertex explosion | Import Sim on with no sim mesh [1] | untick |
| Sleeves stretch to origin after Assemble | bones optimised away [1] | Optimized **High** |
| Collar turns with the head | skinned to neck | remove those weights or lower the collar |
| Edits do nothing in MetaHuman Creator | outfit does not notice [E] | evaluate CA, then OA; Force Graph Re-evaluation |
| My colours / mask reset | dragged OA_ again [E] | drag WI_ |
| Weights painted in Blender ignored | by design [E] | relax maps, or route C |
| Painted map lost | mesh topology changed [E] | transfer: old node → new node, "Use 3D Sim Mesh" |
| Plain grey cloth | material flag | tick **Used with Clothing** |
| See-through inside | one-sided | Two Sided |
| Does not follow body | not under Body | reparent |
| Physics shapes 100× too big | FBX in metres [1] | export in cm |
| Skirt is a sealed blob | HD generation [1] | Smart Mesh, or delete caps |
| Cape folded round the body | AI mesh [1] | rebuild as flat quads; bone-chain physics failed 7 ways for one user |
| Jitters only in final render | temporal samples | cache first |
| Cloth ignores muscle / ML deformer | collides with the undeformed body [E] | collision thickness |
| Packaged game will not start | reported once with cloth plugins on [1] | package a test early |
| Crash adding CA_ to OA_ | heavy mesh | manual evaluation, under 50k, save first |
| Hair explodes (5.7.1) | groom bug [1] | newer version |
