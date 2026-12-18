# mcp-avatar

<p align="center">
  <a href="https://opensource.org/licenses/MIT"><img src="https://img.shields.io/badge/License-MIT-yellow.svg" alt="License: MIT"></a>
  <a href="https://www.python.org/downloads/"><img src="https://img.shields.io/badge/python-3.10+-blue.svg" alt="Python 3.10+"></a>
  <a href="https://modelcontextprotocol.io/"><img src="https://img.shields.io/badge/MCP-compatible-green.svg" alt="MCP"></a>
  <img src="https://img.shields.io/badge/version-0.1.0-blue.svg" alt="Version 0.1.0">
</p>

<p align="center">
  <strong>AI digital human / talking head video generation MCP server.</strong><br>
  Generate videos of portrait photos speaking from text or audio.<br>
  Providers: Hedra + D-ID. Works with Claude Code, Claude Desktop, Cursor, and any MCP-compatible client.
</p>

<p align="center">
  <a href="README_CN.md">中文文档</a>
</p>

## Features

- **Talking head generation** — turn any portrait photo into a speaking video
- **Text or audio input** — provide text (auto TTS) or pre-recorded audio
- **2 providers** — Hedra (best quality) + D-ID (widely used)
- **Async two-step** — submit generation, poll for result (same pattern as mcp-video-gen)
- **Auto-download** — generated videos saved to local disk automatically
- **Provider switching** — choose the best provider per request via `provider` parameter

## Architecture

### How It Works

```
User Prompt -> AI Assistant (Claude / Cursor) -> MCP Server -> Provider API
                                                    |
                                        generate_talking_head() -> task_id
                                        query_avatar_status(task_id) -> download to disk
```

Both providers use an **async pattern**: submit a generation request, get a task ID, then poll until complete. The MCP server handles this transparently — the AI assistant calls `generate_talking_head`, then `query_avatar_status` in a loop until the video is ready.

## Supported Providers

| Provider | API | Free Tier | Quality | Best for |
|---|---|---|---|---|
| **Hedra** | Character API | Trial credits on signup | Best quality talking heads | Production quality |
| **D-ID** | Talks API | 5 minutes free video | Good quality, wide language support | Quick prototyping |

### Provider selection guide

```
Need a talking head video?
  |-- Best quality?
  |   |-- hedra (best lip sync and expression)
  |
  |-- Free trial?
  |   |-- did (5 min free)
  |   |-- hedra (trial credits)
  |
  |-- Have pre-recorded audio?
  |   |-- Both providers support audio input
  |
  |-- Text only (need TTS)?
      |-- Both providers have built-in TTS
```

## Quick Start

### 1. Clone & install

```bash
git clone https://github.com/kevinten-ai/mcp-avatar.git
cd mcp-avatar
uv sync
```

### 2. Configure MCP

Only configure the providers you want to use. At least one API key is required.

<details>
<summary><b>Claude Code (CLI) — recommended</b></summary>

```bash
# Hedra only
claude mcp add -s user mcp-avatar \
  --env HEDRA_API_KEY=your_key \
  -- uv --directory /path/to/mcp-avatar run avatar-gen

# D-ID only
claude mcp add -s user mcp-avatar \
  --env DID_API_KEY=your_key \
  -- uv --directory /path/to/mcp-avatar run avatar-gen

# Both providers
claude mcp add -s user mcp-avatar \
  --env HEDRA_API_KEY=your_key \
  --env DID_API_KEY=your_key \
  -- uv --directory /path/to/mcp-avatar run avatar-gen
```

</details>

<details>
<summary><b>Claude Desktop / Cursor (JSON config)</b></summary>

```json
{
  "mcpServers": {
    "mcp-avatar": {
      "command": "uv",
      "args": ["--directory", "/path/to/mcp-avatar", "run", "avatar-gen"],
      "env": {
        "HEDRA_API_KEY": "your_key",
        "DID_API_KEY": "your_key"
      }
    }
  }
}
```

</details>

### 3. Use it

Ask your AI assistant to generate a talking head video:

```
"Make the person in photo.jpg say 'Hello, welcome to my channel'"
```

The assistant will call `generate_talking_head`, wait, then call `query_avatar_status` to download the result.

## Tools (3 total)

### generate_talking_head

Generate a talking head video from a portrait photo + audio or text.

| Parameter | Type | Required | Description |
|---|---|---|---|
| `image_path` | string | Yes | Path to portrait photo (local file or URL) |
| `text` | string | No* | Text to speak (auto TTS). *Either text or audio_path required. |
| `audio_path` | string | No* | Pre-recorded audio file. *Either text or audio_path required. |
| `provider` | string | No | Provider: hedra, did. Default: first available. |
| `output_directory` | string | No | Directory to save video. Default: ./output |

### query_avatar_status

Check generation status and download the result video.

| Parameter | Type | Required | Description |
|---|---|---|---|
| `task_id` | string | Yes | Task ID from generate_talking_head |
| `provider` | string | Yes | Provider that was used |
| `output_directory` | string | No | Directory to save video |

### list_providers

List all available avatar generation providers with descriptions and pricing.

## API Key Registration Guide

<details>
<summary><b>1. Hedra — Best Quality Talking Heads</b></summary>

| Item | Detail |
|---|---|
| Platform | Hedra |
| URL | https://www.hedra.com |
| Free Tier | Trial credits on signup |
| Env Var | `HEDRA_API_KEY` |

**Steps:**
1. Visit https://www.hedra.com -> Sign Up
2. Go to API settings / Developer dashboard
3. Create an API key -> copy

> Hedra produces the best quality lip sync and facial expressions.

</details>

<details>
<summary><b>2. D-ID — Digital Human Platform</b></summary>

| Item | Detail |
|---|---|
| Platform | D-ID |
| URL | https://www.d-id.com |
| Free Tier | **5 minutes of free video** |
| Env Var | `DID_API_KEY` |

**Steps:**
1. Visit https://www.d-id.com -> Sign Up
2. Go to https://studio.d-id.com/account-settings -> API Keys
3. Create an API key -> copy (the key is already base64 encoded)

> D-ID supports 100+ languages via built-in TTS and has wide ecosystem support.

</details>

## Environment Variables

| Variable | Provider | Required |
|---|---|---|
| `HEDRA_API_KEY` | Hedra | At least one provider |
| `DID_API_KEY` | D-ID | must be configured |
| `AVATAR_OUTPUT_DIR` | All providers | Optional, default: `./output` |

## Troubleshooting

### Common Errors

| Error | Root Cause | Solution |
|---|---|---|
| `No providers configured` | No API keys set | Set at least one provider's API key in MCP env config |
| `Unknown provider: xxx` | Typo or provider not configured | Check `list_providers` for available options |
| `Either text or audio_path is required` | No speech input provided | Provide either `text` or `audio_path` parameter |
| `Still processing` | Video not ready yet | Normal — call `query_avatar_status` again in 30 seconds |

### Provider-Specific Errors

| Error | Provider | Solution |
|---|---|---|
| `Hedra upload init failed` | Hedra | Check API key is valid, file exists and is a supported image format |
| `D-ID API error: Unauthorized` | D-ID | Check `DID_API_KEY` is correct (should be base64 encoded) |
| `Auto-download failed` | Both | Video URL may have expired. Retry query or regenerate. |

### Tips

- **Image quality matters** — use a clear, front-facing portrait photo for best results
- **Audio format** — MP3 and WAV are widely supported. Keep audio under 60 seconds.
- **Polling interval** — both providers typically take 30-120 seconds. The AI assistant will poll automatically.

## Project Structure

```
src/avatar_gen/
|-- __init__.py
|-- __main__.py
|-- server.py              # MCP server + tool handlers
|-- providers/
    |-- __init__.py        # BaseProvider abstract class + AvatarResult + registry
    |-- hedra.py           # Hedra Character API
    |-- did.py             # D-ID Talks API
```

### Adding a New Provider

1. Create `src/avatar_gen/providers/your_provider.py`
2. Implement `BaseProvider` (properties: `name`, `description`, `pricing_info`; methods: `generate()`, `query()`)
3. Register in `server.py:_init_providers()` with env var check
4. Provider appears automatically in `list_providers` and `generate_talking_head` tool schema

## Local Development

```bash
git clone https://github.com/kevinten-ai/mcp-avatar.git
cd mcp-avatar
uv sync

# Run directly
uv run avatar-gen

# Debug with MCP Inspector
npx @modelcontextprotocol/inspector uv --directory . run avatar-gen
```

## Related Projects

- [mcp-video-gen](https://github.com/kevinten-ai/mcp-video-gen) — AI video generation MCP server (7 providers)
- [mcp-image-gen](https://github.com/kevinten-ai/mcp-image-gen) — AI image generation MCP server (Gemini + Imagen)
- [mcp-3d-gen](https://github.com/kevinten-ai/mcp-3d-gen) — AI 3D model generation MCP server

## License

MIT — see [LICENSE](LICENSE) for details.
