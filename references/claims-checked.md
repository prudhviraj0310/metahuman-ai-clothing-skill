# YouTube tips, cross-checked

| What videos say | Verdict | Evidence |
|---|---|---|
| "Use the resizable outfit for a dress with physics" | **False** through MetaHuman Creator | Epic staff 2026-08-05: it strips the sim mesh. Epic artist on the April 2026 CLO livestream, asked the same: "not yet" |
| "Resizable dress physics is impossible" | **False** | Same post: Resizing Graph, Strip Sim Mesh = false |
| "Rig the clothes in Blender first" | **Wasted** for resizable outfits, right for route E | Epic: weights are recopied from the body |
| "Right-click → Open in Dataflow Editor" | **Outdated** | Default editor since 5.8 |
| "Enable Chaos Cloth Asset Editor" | **Outdated** | Deprecated in 5.8 |
| "Always use Closest Point" | **Half true** | Epic's own pages differ: tight = Closest Point, loose = Inpaint |
| "More polygons look better" | **False** for cloth | Epic, Talisman: 90k looked worse |
| "Add a backstop to stop clipping" | **Tight clothes only** | Epic, two sources |
| "Raise iterations to fix everything" | **False** | Fixes convergence, not bad weights, pose or width |
| "Self-collision fixes layers" | **True but costliest** | Epic: gap, then cloth-to-cloth, then self-collision |
| "Paint Max Distance white at hem, black at waist" | **True** | Epic |
| "Weld the sim mesh" | **True** | Epic: "Weld it or regret it" |
| "Capsules are enough for a skirt" | **Sometimes** | Epic prefers a triangle collider when quality matters; 5.8 wide capsules help |
| "You need Marvelous Designer" | **False** | Epic: panels not required, any static mesh works |
| "Add Leaf Bones off, smoothing Face" | **Fine** | harmless for mesh-only export |
| "Houdini puts clothes on MetaHumans" | **Misleading** | Epic's tool does rig and hair only |
| "Alembic from Houdini for game characters" | **False** | Plays back a fixed shot only |
| "Crank substeps in Chaos too" | **False** for games | Epic shipped 2 substeps, 2 iterations |
| "5 substeps in Vellum" | **True** | SideFX docs and Jeff Lait masterclass |
| "AI can fit the clothes for you" | **Not yet** | Creators fit by hand |
| "Tripo P2 gives perfect quads" | **Mostly** | Tested by one creator who uses referral links: clean quads, sleeves stay open; cloth loops and textures still need fixing |
| "Tripo HD is best quality" | **Not for clothes** | One careful test: sealed openings. Not confirmed by Tripo |

## Still unknown
- Any of this in 5.9. Nobody has published a 5.9 clothing tutorial yet.
- Whether Epic has lifted the single-sim-mesh limit since 5.6.
- Good Max Distance and stiffness values for your dress; they depend on the mesh.
