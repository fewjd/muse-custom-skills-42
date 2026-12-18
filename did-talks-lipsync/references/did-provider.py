"""D-ID Talks API — digital human talking head generation."""

from __future__ import annotations
import base64
import mimetypes
from pathlib import Path

import httpx
from . import BaseProvider, AvatarResult

API_BASE = "https://api.d-id.com"


class DIDProvider(BaseProvider):
    def __init__(self, api_key: str):
        self.api_key = api_key

    @property
    def name(self) -> str:
        return "did"

    @property
    def description(self) -> str:
        return "D-ID Talks API - Digital human talking head video generation"

    @property
    def pricing_info(self) -> str:
        return "Free trial: 5 minutes of video. Paid plans from $5.90/month."

    def _headers(self) -> dict[str, str]:
        return {
            "Authorization": f"Basic {self.api_key}",
            "Content-Type": "application/json",
        }

    def _encode_local_file(self, file_path: str) -> str:
        """Encode a local file as a data URL for D-ID API."""
        path = Path(file_path)
        content_type = mimetypes.guess_type(str(path))[0] or "application/octet-stream"
        data = base64.b64encode(path.read_bytes()).decode("utf-8")
        return f"data:{content_type};base64,{data}"

    def _is_url(self, path: str) -> bool:
        return path.startswith("http://") or path.startswith("https://")

    async def generate(
        self,
        image_path: str,
        text: str | None = None,
        audio_path: str | None = None,
    ) -> AvatarResult:
        # Prepare source image
        if self._is_url(image_path):
            source_url = image_path
        else:
            source_url = self._encode_local_file(image_path)

        # Build request body
        body: dict = {
            "source_url": source_url,
        }

        if audio_path:
            # Use audio file as input
            if self._is_url(audio_path):
                body["script"] = {
                    "type": "audio",
                    "audio_url": audio_path,
                }
            else:
                audio_data_url = self._encode_local_file(audio_path)
                body["script"] = {
                    "type": "audio",
                    "audio_url": audio_data_url,
                }
        elif text:
            # Use text with TTS
            body["script"] = {
                "type": "text",
                "input": text,
            }
        else:
            return AvatarResult(
                task_id="", status="failed",
                error="Either text or audio_path is required",
            )

        async with httpx.AsyncClient() as client:
            resp = await client.post(
                f"{API_BASE}/talks",
                headers=self._headers(),
                json=body,
                timeout=60.0,
            )
            try:
                data = resp.json()
            except Exception:
                return AvatarResult(
                    task_id="", status="failed",
                    error=f"HTTP {resp.status_code}",
                )

            if resp.status_code not in (200, 201, 202):
                msg = data.get("description") or data.get("message") or data.get("error") or str(data)
                return AvatarResult(
                    task_id="", status="failed",
                    error=f"D-ID API error: {msg}",
                )

            task_id = data.get("id") or ""
            return AvatarResult(task_id=task_id, status="processing")

    async def query(self, task_id: str) -> AvatarResult:
        async with httpx.AsyncClient() as client:
            resp = await client.get(
                f"{API_BASE}/talks/{task_id}",
                headers=self._headers(),
                timeout=30.0,
            )
            try:
                data = resp.json()
            except Exception:
                return AvatarResult(
                    task_id=task_id, status="failed",
                    error=f"HTTP {resp.status_code}",
                )

            status = data.get("status", "").lower()

            if status == "done":
                video_url = data.get("result_url") or data.get("video_url")
                return AvatarResult(task_id=task_id, status="success", video_url=video_url)
            elif status in ("error", "failed", "rejected"):
                msg = data.get("error", {})
                if isinstance(msg, dict):
                    msg = msg.get("description") or msg.get("message") or "Generation failed"
                return AvatarResult(task_id=task_id, status="failed", error=str(msg))
            else:
                # started, created, processing
                return AvatarResult(task_id=task_id, status="processing")
