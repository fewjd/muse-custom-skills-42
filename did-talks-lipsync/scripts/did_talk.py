#!/usr/bin/env python3
"""D-ID Talks API: turn a portrait photo plus audio into a talking-head video.

Usage:
    python3 did_talk.py --image boss.jpg --audio line1.mp3 --output ./output

The API key comes from the DID_API_KEY environment variable only. Never put
the key in this file, in any other file, in chat, or in logs. The key belongs
to the user and is passed only as the env var of the single run that needs it.

API: POST https://api.d-id.com/talks, poll GET /talks/{id} until done,
then download result_url. Free trial: 20 credits, about 5 minutes of video,
watermarked, 14-day trial. One credit covers up to 15 seconds of video.
"""

import argparse
import base64
import json
import mimetypes
import os
import sys
import time
import urllib.request
import urllib.error

API_BASE = "https://api.d-id.com"


def fail(message):
    print(f"ERROR: {message}", file=sys.stderr)
    sys.exit(1)


def data_url(path):
    content_type = mimetypes.guess_type(path)[0] or "application/octet-stream"
    with open(path, "rb") as f:
        encoded = base64.b64encode(f.read()).decode("utf-8")
    return f"data:{content_type};base64,{encoded}"


def api_request(method, url, api_key, body=None):
    headers = {
        "Authorization": f"Basic {api_key}",
        "Content-Type": "application/json",
    }
    data = json.dumps(body).encode("utf-8") if body is not None else None
    request = urllib.request.Request(url, data=data, headers=headers, method=method)
    try:
        with urllib.request.urlopen(request, timeout=60) as response:
            return response.status, json.loads(response.read().decode("utf-8"))
    except urllib.error.HTTPError as e:
        try:
            payload = json.loads(e.read().decode("utf-8"))
        except Exception:
            payload = {}
        message = payload.get("description") or payload.get("message") or str(payload)
        fail(f"D-ID API error (HTTP {e.code}): {message}")
    except urllib.error.URLError as e:
        fail(f"Network error calling D-ID: {e.reason}")


def main():
    parser = argparse.ArgumentParser(description="D-ID talking-head video from photo + audio")
    parser.add_argument("--image", required=True, help="Portrait photo file")
    parser.add_argument("--audio", help="Audio file to speak (mp3 or wav)")
    parser.add_argument("--text", help="Text to speak with built-in voice (use instead of --audio)")
    parser.add_argument("--output", default="./output", help="Directory for the result video")
    parser.add_argument("--poll-seconds", type=int, default=15, help="Seconds between status checks")
    parser.add_argument("--timeout-minutes", type=int, default=10, help="Max minutes to wait")
    args = parser.parse_args()

    api_key = os.environ.get("DID_API_KEY", "").strip()
    if not api_key:
        fail("No D-ID API key. Set DID_API_KEY for this run only; "
             "get a free key at d-id.com (studio.d-id.com/account-settings, API Keys).")

    if not args.audio and not args.text:
        fail("Give --audio or --text so the photo has something to say.")
    if not os.path.isfile(args.image):
        fail(f"Image not found: {args.image}")
    if args.audio and not os.path.isfile(args.audio):
        fail(f"Audio not found: {args.audio}")

    body = {"source_url": data_url(args.image)}
    if args.audio:
        body["script"] = {"type": "audio", "audio_url": data_url(args.audio)}
    else:
        body["script"] = {"type": "text", "input": args.text}

    status, data = api_request("POST", f"{API_BASE}/talks", api_key, body)
    task_id = data.get("id", "")
    if not task_id:
        fail(f"D-ID did not return a task id: {data}")
    print(f"Task created: {task_id}")

    deadline = time.time() + args.timeout_minutes * 60
    while time.time() < deadline:
        time.sleep(args.poll_seconds)
        status, data = api_request("GET", f"{API_BASE}/talks/{task_id}", api_key)
        state = str(data.get("status", "")).lower()
        print(f"Status: {state}")
        if state == "done":
            video_url = data.get("result_url") or data.get("video_url")
            if not video_url:
                fail(f"Task done but no video URL in response: {data}")
            os.makedirs(args.output, exist_ok=True)
            out_path = os.path.join(args.output, f"did-{task_id}.mp4")
            try:
                urllib.request.urlretrieve(video_url, out_path)
            except Exception as e:
                fail(f"Download failed: {e}")
            print(f"Saved: {out_path}")
            return
        if state in ("error", "failed", "rejected"):
            error = data.get("error", {})
            if isinstance(error, dict):
                error = error.get("description") or error.get("message") or "Generation failed"
            fail(f"Generation failed: {error}")

    fail(f"Timed out after {args.timeout_minutes} minutes waiting for task {task_id}. "
         f"Check status later with the task id.")


if __name__ == "__main__":
    main()
