# Existing Claude skills reviewed (2026-12-11)

Read on GitHub only. **Nothing was installed.**

| Skill | Stars | Verdict |
|---|---|---|
| **EpicGames/unreal-engine-skills-for-claude-code-plugin** (MIT) | 2,144 | **Official. Install on the Unreal machine.** Lets Claude drive the editor. `/plugin install unreal-engine-skills-for-claude-code@claude-plugins-official`. Executes arbitrary Python in the editor, so save first |
| **scenario-labs/skills** (MIT) | 5,011 | Best general 3D set: Blender retopology / export / sculpt, Maya, ZBrush, 3ds Max, Unreal. No cloth or Houdini skill by name. Some parts push its paid service |
| sideshowroberto/vfx-agent-toolkit (MIT) | 24 | Houdini, Unreal, Blender automation. No Vellum or MetaHuman skill by name |
| 3dhermit/houdini-agent-skills (MIT) | 3 | Houdini 22 pyro / destruction / water. No cloth builder |
| MixonUP/3d-production-skills (no licence) | 0 | Has the only cloth skill found, `unreal-cinematic-cloth`, in Russian. Good debugging method. No licence, so read, do not copy |
| capoomgit/houdini-mcp (MIT) | 316 | Connects Claude to a running Houdini |

No existing skill covered AI garment → MetaHuman → physics. That gap is why this one exists.

Epic's plugin: `list_toolsets` → `describe_toolset(s)` → `call_tool`. Check whether a cloth toolset is listed; one forum user names
*ChaosClothAssetToolset*. The engine's source on GitHub needs an Epic-linked account, so source was **not** checked here.
