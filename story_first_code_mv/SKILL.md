# Story first code drawn MV

## Set the order of work

- Treat this skill as the workflow and quality gate for a code drawn, pixel style or scene narrative MV. Use the pixel, code driven, paper cut and motion skills for drawing technique, and follow this skill plus the user's latest instruction where they conflict on story, replica fidelity, decoration, approval or delivery.

- Decide the mode out loud before storyboarding. An original MV gets a new story, while a replica follows the reference as set out below, and the latest instruction governs. An earlier request for creative variation is superseded when the user then says to match the reference, and a later request to vary it supersedes replica mode in turn.

- Verify the audio is really the named song and version before storyboarding. Check duration and listen to or transcribe a short section, because a file name alone has proved unreliable.

- Show the song understanding and storyboard first and wait for changes. Name the emotional turn, the chorus moment and where the story climax lands.

- In original mode, write a complete little story with a beginning, a turn and an ending before drawing shots. Treat the lyrics as background music for that story, not as a list of literal actions to illustrate line by line.

- Show the protagonists as pictures next and wait for approval. Change hair, clothes and face shape at this stage, not after a render.

- Show story stills, or render only the chorus or a short sample, before the full song. Stop and re-route at once when the user says wait or stop, and do not finish the old plan first.

- State a concrete progress point and a rough time before a long render. Update during the render so the user does not have to keep asking whether it is done.

## Match the reference when the user asks for the same

- Follow the reference for story, scene count and order, start point in the song, props, effects, opening and the transition into each scene.

- Enumerate the reference before rendering anything. List every scene with its lyric or time point and the transition into the next scene, state the total count, and show that list for correction.

- Label a subset as a sample of the stated total. Never present a sample set of stills as if it were the whole reference, and say plainly which parts of the reference could not be watched or heard so unseen scenes and transitions are not claimed as matched.

- Build a transition inventory from the reference and reuse its few types in its rotation, such as hard cuts, slow push and pull, a frame or window growing into the next scene, torn paper panels sliding in, or elements stamping in. Do not substitute fades or invent a new fancy transition per scene, and show a short transition sample before the full render when transitions are the point of the reference.

- Say where the result falls short instead of claiming sameness. Compare a reference frame and your still side by side, name the concrete gap in silhouette, shading or decoration, and offer the closer route, such as cutting pixel sprites from the approved protagonist picture, before rendering the whole song.

## Draw scenes that read at a glance

- Draw every real object large enough to recognise, with a clear silhouette, an outline and two or three shade bands that follow its form. Add detail, shadow and texture before adding decoration.

- Keep decoration sparse, neat and aligned. Use recognisable shapes such as a moon, a milky way band, cross shaped stars, a constellation, a shooting star, outlined hearts, veined petals or stemmed leaves.

- Never scatter random dots, speckles or particles as a substitute for a scene or an object, and keep ground and sky clean. Check each still by asking whether a viewer can name the place and the main objects without the caption, and redraw any still that fails that test before animating it.

- Make objects and people actually move with eased, detailed motion rather than stiff sliding. Slow down circling or meeting camera moves.

- Lock the protagonists from the approved picture and reuse that same sprite or drawing in every scene. Never redraw the lead per scene and let the face, hair or body drift, and compare each still against the approved picture before animating it.

- Draw crowds in the same style as the lead, with every face fully visible and no round featureless face at the back. Keep crowd hands down and eyes on the protagonist, and use pointing only in a confrontation scene with fingers aimed at the protagonist.

- Seat or stand characters in the scene with foreground occlusion and a contact shadow. Never paste a character on top of a plane, train, desk or other surface so it floats or looks stuck on.

- Move each character as one whole body with a float or tilt. Never split the body at a seam to fake a sway, and check a moving sample for seams before the full render.

- Give glossy props a bright highlight and a darker shade band so they read as shiny, the way a polished bean or bead does in the reference.

- Show a walk sample before a full render whenever characters walk. Prefer a leisurely glide with feet lightly hidden in thin mist when a detailed side gait or round side face looks wrong, keep the face oval with a small chin, and leave the nose off unless the user asks for one.

- Put the song title large and the story name small in the opening. Animate any counter or badge upgrade with a bounce, a sparkle burst and a rising number instead of a silent swap.

## Align lyrics to the real vocal

- Build the lyric timeline from the actual audio, using timed lyrics or alignment against the vocal, never from evenly spaced guesses.

- Verify alignment near the end of the song as well as at the opening. Drift that grows through the second half is the known failure, so check the last chorus line by line before delivering.

- Keep lyric text clear of faces and key action, and do not add explanatory labels beside the lyrics unless the user asks.

## Encode and deliver so it plays first time

- Encode the deliverable as H.264 High profile with yuv420p pixel format. Never deliver yuv444p, which phones and common editors reject.

- Match the resolution and frame rate the user asked for, such as 1080p at 60 frames per second, in that same compatible encoding. Do not drop to a blurry lower resolution or a lower frame rate to fix playback.

- Verify the finished file with `ffprobe` before sending it. Confirm codec, profile, pixel format, width, height, frame rate and duration against the request.

- Send large video as a download link with its expiry stated, rather than relying on an in chat attachment that may fail to load on the phone. Use the file hosting skill for the link and say who can open it.

- Give a posting title and caption with the finished video when the user is making it to post. Keep the old version file when a re-render replaces it, so a worse cut never destroys a good one.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Offer a silent cut only when the user has no audio yet or plans to add sound themselves. Align and mux their audio when they send it.
