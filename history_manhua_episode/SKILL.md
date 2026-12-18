# History manhua episode

## Agree the episode and the motion mode

- Treat each named historical figure as one vertical episode of about 90 seconds, built as a complete rise and fall arc with a hook in the first line. Start only the figure the user picks.

- Name the motion mode in plain words before rendering. The default is a static composite frame with a slow push in or pull out, and the figure does not move inside the frame.

- Never present whole body float, tilt, breathing scale or a walk in of a cut out figure as real motion. Call that sticker motion when you offer it, and say it has no leg gait and no lip movement.

- Offer true AI video only as its own mode, and say before generating that it spends video generation quota, can hit a weekly limit part way through an episode, and holds the face less steadily across segments. Generate it only after the user agrees to spend that quota for this episode.

- When the user reverses the motion mode, confirm the new mode and remake in it at once. Do not ask which earlier version they downloaded or defend the version they just rejected, and sort out version names after the remake is under way.

- Stop and re route at once when the user says wait or stop. Do not finish the render or the plan that was already in motion.

## Write the script and settle the voice

- Show the narration script before voicing and rendering, with its character count and estimated duration. Wait for approval on a new figure or a new arc, even when earlier episodes in the series went straight through.

- Keep disputed dates, ages and anecdotes hedged or out of the script. Mark a famous saying as a later summary when the record does not support it as a literal event, and keep a short fact check list with the script file.

- Separate a free skill from its paid pipeline before the first paid step. Say which parts are free, which voice or image service would cost money or need an API key, and which free route you will use instead, then get a fresh yes for any paid or key step.

- Use the previously approved deep and composed male narration voice in a commentary tone unless the user asks for another voice. Confirm that tone plainly when the user checks it, rather than re recording to prove it.

- Keep one narration sentence per shot where you can, so subtitles, year cards and frames stay in step with the voice.

## Lock the face before the full render

- Show a face proof and a contact sheet of the planned frames before rendering the whole episode. Change the face at this stage, not after a full cut is delivered.

- Draw the figure at the age each stage of the story needs, mature and weathered where the figure is mature, never as a young idol drama lead. Keep one locked face across every shot, with the same face shape, brow, jaw, hair and facial hair where the figure has it, and compare each frame against the proof before assembly.

- Reject a frame whose face has drifted or whose shot order jumps against the narration. When a cover is made, reject a visible band or seam across it and lay its text over the whole image in one pass.

- Remake the whole episode on the approved face when the user approves a new proof. Do not patch only the shots the user happened to mention.

## Render the episode

- In static mode, compose each shot as one finished still with the figure fixed inside the scene, then move only the whole frame in a slow push or pull. Add no float, tilt, walk in, particles or swaying props.

- In true AI mode, generate segment by segment from the approved frames and check each segment for face drift and real gait before assembly. Keep the narration and subtitles matched to the segments that actually exist.

- Use hard cuts between shots, with sentence subtitles, a year or event card where the story turns, and an AI generated mark. Keep subtitle lines clear of the face.

- Check a contact sheet of extracted frames before delivery. Confirm subtitles do not break badly, the cover figure is complete when a cover is made, and the first and last frames match the hook and the ending.

- Encode as H.264 High profile with yuv420p, 1080 by 1920, and verify codec, pixel format, size and duration with `ffprobe` before sending.

## Deliver the posting package

- Send the finished episode as a download link with its expiry stated, plus the duration in the same message. Keep earlier versions on disk under distinct names that say the motion mode, so a static, sticker and true AI cut are never confused.

- Give a posting title and caption with the episode, and a 1080 by 1440 cover when the user asks for one. Reuse the same title on the cover and in the message.

- State plainly what is missing when quota or a failed segment shortens an episode, including how many segments were planned and made, and do not call a shortened cut the full episode. When quota is exhausted, do not promise when it recovers, and offer the static episode, script and cover work that does not need it instead.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Offer a short true AI motion sample from one approved frame before spending quota on a whole episode, so the user can judge real gait and face drift cheaply.

- Offer the next figure choices with a one line arc for each when an episode finishes, and let the user pick rather than starting the next render unasked.
