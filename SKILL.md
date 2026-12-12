---
name: metahuman-ai-clothing
description: Turn a Tripo or Meshy AI-generated garment (dress, skirt, jacket, armor, full outfit) into realistic MetaHuman clothing with working cloth physics in Unreal Engine 5.8/5.9, using Blender, Houdini, CLO/Marvelous or Style3D along the way. Covers reference images, mesh cleanup, fitting, Cloth Asset / Outfit Asset / Wardrobe Item, Chaos Cloth tuning, Houdini Vellum, clipping fixes. Also pulls transcripts from YouTube links. Use for any 3D-model-to-MetaHuman clothing, Chaos Cloth, Vellum garment or AI-clothing question.
---

# AI garment → MetaHuman clothing

Built from YouTube transcripts cross-checked against Epic, SideFX and Blender documentation, GitHub and Unreal forums.
**Nothing here has been run in Unreal yet.** UE 5.9 shipped 2026-12-10. When the editor disagrees, trust the editor and fix this file.

Evidence tags: **[E]** official docs or a named vendor employee · **[2+]** several independent videos · **[1]** one person, unverified.
When a video contradicts [E], follow [E]. Most cloth videos predate UE 5.8 and use an editor Epic has since deprecated.

Read the file you need:
| Need | File |
|---|---|
| Image prompts, Tripo/Meshy, mesh cleanup, fitting | `references/generation.md` |
| Unreal click-by-click, node graphs, per version | `references/unreal-recipes.md` |
| Making it move like real fabric | `references/cloth-physics.md` |
| Houdini, and CLO / Marvelous / Style3D / Maya | `references/houdini-and-other-apps.md` |
| Something looks wrong | `references/troubleshooting.md` |
| Is this YouTube tip true? | `references/claims-checked.md` |
| Other people's Claude skills worth using | `references/other-skills.md` |
| Every video found | `references/sources.md` |
| New YouTube link to read | `python3 -I scripts/yt_transcript.py <link>` (needs yt-dlp) |

Full transcripts and Epic's guides: `~/GameClothing/research/metahuman-clothing/` (`transcripts/`, `epic-docs/`, `epic-tutorials/`). Grep these before answering.

## Pick the route first

| Garment | Route |
|---|---|
| Fitted top, trousers, bodysuit, must fit many bodies | **A. Resizable outfit.** No physics [E] |
| **Dress, skirt, cape, coat tails, one character** | **B. Chaos Cloth Component.** Real physics. Default for a dress |
| Dress with physics on several body sizes | **B+. Resizing Graph** with Strip Sim Mesh = false, then B [E] |
| Armor, buckles, pouches | **C. Skeletal mesh**, weighted 100% to one bone |
| Film shot, no gameplay | **D. Houdini Vellum or CLO/Marvelous**, cached |
| Dress that only needs to follow the body, no sim | **E. Skeletal mesh you skinned yourself**, extra skirt bones allowed. Loads in MetaHuman Creator on its matching body, never resizes [E] |

Key fact [E]: putting an outfit through MetaHuman Creator **deletes its cloth physics**. Anything that must sway is added to the
Blueprint as a Chaos Cloth Component instead.

## Pipeline

1. **Body.** Make the MetaHuman, export its full-body mesh, screenshot it in A-pose. Deep armpit or inner-thigh creases trap cloth:
   soften them with the body sliders *before* exporting [E].
2. **Picture.** AI-dress the screenshot, then cut out the garment alone. One garment per image.
3. **Generate.** Tripo Smart Mesh, or Meshy + remesh. Openings must be open.
4. **Judge the mesh.** Wearable as is → clean it. Folded, double-walled or fused to a body → use it as a *reference* and rebuild
   clean quads over it. Flowing pieces usually need the rebuild [2+].
5. **Two meshes.** Render mesh (pretty, can be thick) and sim mesh (one thin welded layer, even quads, same position).
6. **Fit** by hand to the A-pose, 10–15 min.
7. **Hem test before anything else:** the hem must be wider than the walking stride. If not, widen the pattern; no physics
   setting fixes a skirt that is too narrow [E, SideFX].
8. **Unreal.** Static-mesh import → route.
9. **Tune in this order:** skinning only → Max Distance → long-range attachment → collision → fabric → wind. See `cloth-physics.md`.
10. **Check moving:** arms up, walk, run, sit, sudden stop. Then a packaged build early, not just the editor.

## Debug rule
Look at three things separately [idea from MixonUP's cloth skill]: (1) physics off, skinning only; (2) sim mesh only; (3) render mesh.
Broken in 1 = weights or pose. Broken in 2 = physics or collision. Broken only in 3 = render and sim mesh do not match.
More solver iterations will not fix 1 or 3.

## Ten rules
1. Import garments as **static** mesh; resizable outfits recopy weights from the body and discard yours [E].
2. Weights: **Inpaint** for loose cloth, **Closest Point** for skin-tight or sim→render [E].
3. Unconnected Max Distance map = everything uses the Low value = cloth that never moves [E].
4. Weld every seam of the sim mesh [E].
5. Leave a gap between layers, and at armpit and crotch [E].
6. Fewer render vertices can look *better*: the render mesh is shrink-wrapped to the sim mesh, so dense meshes show its facets [E].
7. Hard objects (buckles, buttons) stay out of the sim mesh [E].
8. Backstops for tight clothes; not for loose skirts, where they look like an invisible wall [E].
9. Evaluate and save the Cloth Asset **before** the Outfit Asset. Outfits do not notice changes on their own [E].
10. After the first drop, drag the **WI_** asset into MetaHuman Creator, never the OA_ [E].

## Claude's part
- Good: mesh repair, retopo, weight transfer, batch import/export, rebuilding from measurements [2+].
- Poor: fitting by eye. Ask the user to do the fit pass [1].
- In Unreal: Epic's official plugin plus the built-in MCP server, see `other-skills.md`. Epic documents a scripted call that creates a
  Cloth Asset from a Dataflow template. Save first; it can run arbitrary Python in the editor.
