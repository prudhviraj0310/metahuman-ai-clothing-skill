# metahuman-ai-clothing

A Claude Code skill: turn a Tripo or Meshy AI-generated garment into MetaHuman clothing with working Chaos Cloth physics in Unreal Engine 5.8/5.9.
Covers Blender, Houdini, CLO/Marvelous and Style3D along the way.

Built from YouTube tutorials cross-checked against Epic, SideFX and Blender documentation and Unreal forum staff answers.
Each claim is tagged by how well it is supported. Not yet tested in Unreal 5.9.

## Install
```
git clone https://github.com/prudhviraj0310/metahuman-ai-clothing-skill ~/.claude/skills/metahuman-ai-clothing
```
Then in Claude Code: `/metahuman-ai-clothing`.

## Contents
- `SKILL.md` — routes, pipeline, rules
- `references/` — Unreal recipes, cloth physics, generation, Houdini and other apps, troubleshooting, fact-checked YouTube claims, other skills, video list
- `scripts/yt_transcript.py` — paste a YouTube link, get its transcript (needs `yt-dlp`; set `YT_TRANSCRIPT_DIR` to choose where it saves)
