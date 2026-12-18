# VoiceStudio voice matching

## Start the local service first

- Check `http://127.0.0.1:3900/health` before the first generation in a session. The local VoiceStudio service does not survive every restart or overnight stop.

- Restart it with `~/workspace/voicestudio/start_server.sh` when the health check fails, then check `/health` again before generating. Tell the user plainly that the service had stopped and is back.

- Pass `engine=omnivoice-gguf` on every `/generate` call. The default engine is not installed on this machine and omitting the engine returns HTTP 500.

- Keep lines short and warn the user about the wait before generating. The lightweight GGUF model runs on CPU here and took about 53 seconds for a 1.33 second test line.

- Stay on the lightweight GGUF model unless the user asks for more. Available memory on this shared machine is the bottleneck and the larger models are not load tested.

## Match a reference timbre

- Listen to the reference recording first and note its pitch range, apparent age, energy and speaking speed. Transcribe the exact reference line before reusing it for comparison.

- Generate three designed variants of the same short test line the user named. Vary one dimension at a time, such as pitch or apparent age, so the user can pick by ear.

- Say clearly that designed variants imitate the timbre and are not an exact clone. Never promise the reference voice itself.

- Treat direct cloning with `ref_audio` and `ref_text` as unreliable on the lightweight model. Two observed attempts leaked reference words with dropped pitch, then matched pitch with garbled words.

- Try direct cloning at most once with a clean reference when the user insists on it. Fall back to the designed variants when the result leaks words or loses intelligibility, and say why.

## Check and deliver

- Verify each sample is intelligible and that its pitch sits near the reference before sending it. Drop or regenerate any sample with garbled or leaked words.

- Send the variants together with one short line on how they differ and which is closest. Ask once which one to keep or what script to dub next.

- Do not send unsolicited follow up samples or greetings to chase a verdict. Wait for the user to pick a variant or send a script.

- Keep OmniVoice output to personal use. Its weights are non commercial, so do not use it for store promotion audio.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Offer preset text to speech through the spoken audio route when the user needs a clear voice quickly and timbre matching does not matter.

- Offer to record the chosen variant saying the reference line itself when the user wants a direct side by side comparison.
