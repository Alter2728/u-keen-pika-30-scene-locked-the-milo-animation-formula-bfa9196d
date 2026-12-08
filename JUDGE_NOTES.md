# Judge filter notes — Milo Animation Formula

Five candidates, scored by `~/workspace/makefun/judge/judge_text.py` with the
bounty judge criteria verbatim, in order:

1. Gives a prompt formula for AI animation video of Milo the Orange Cat and
   the Rain Lantern applied scene by scene, and loses to any entry on the
   subject.
2. Locks the character: the same cat, the same design and proportions,
   described the same way in every scene, so nothing drifts between shots.
3. Locks the sound: music, ambience and voice direction carried scene to
   scene, with the rain and the lantern's hum consistent throughout.
4. Names a concrete workflow, tool chain and settings, with parameters and
   steps a production could follow without guessing.
5. Raises visual quality: lighting, colour and camera language that suit the
   story and stay coherent from the first frame to the last.

Round 1 (Ollama model still loading, 3 heuristic fallbacks): top tied 76/100.
Round 2 (Ollama qwen2.5:7b real model, all five): 73 / 73 / 70 / 65 / 50.
Winner: candidate 2 "SEED-LOCKED MILO PIPELINE" (860 chars, gate 1–1000),
73/100, pairwise winner over the tied runner-up, verdict submit. Score above
60, so no revision round. Outputs: `judge/candidates_milo_20261208.json`,
`judge/judge_milo_20261208_r2.txt`.
