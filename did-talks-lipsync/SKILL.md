# D-ID Talks Lip Sync (Free Trial)

## Make a photo speak

- Turn one portrait photo plus an audio file into a talking-head video whose mouth moves with the audio.
- Run `~/workspace/custom-skills/did-talks-lipsync/scripts/did_talk.py` with `--image`, `--audio`, and `--output`.
- Pass the API key only as the `DID_API_KEY` environment variable of the single run that needs it.
- Never write the key into a file, into chat, into memory, or into logs.
- The script creates the task, polls until it finishes, then downloads the MP4 into the output directory.

## Free trial limits

- A new D-ID account gets 20 free credits, about 5 minutes of video, on a 14-day trial.
- One credit covers up to 15 seconds of video, so a 26-second clip costs 2 credits.
- Trial videos carry a D-ID watermark.
- Check the remaining balance on the D-ID dashboard, not by guessing from past runs.

## What it cannot do

- D-ID animates a still photo. It does not re-lip-sync an existing video.
- When the user wants a person in existing footage to speak different words, say so plainly and use the duix skill instead, which re-lip-syncs video but needs paid credits.
- Keep each clip short and front-facing. Use a clear, front-facing portrait photo for the best mouth match.
- Keep audio under 60 seconds per clip and in MP3 or WAV.

## Get the key

- The user signs up free at d-id.com and creates a key at studio.d-id.com/account-settings under API Keys.
- Ask for the key through Muse's secure API-access entry, never in chat.
- If the API answers Unauthorized, the key is wrong or expired. Ask the user to check it on the D-ID dashboard and give a fresh one.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.
