from __future__ import annotations

import os
from dataclasses import dataclass
from typing import Any

import requests


@dataclass(frozen=True)
class RunpodServerlessClient:
    endpoint_id: str
    api_key: str
    timeout_s: int = 600

    @classmethod
    def from_env(cls) -> "RunpodServerlessClient":
        endpoint_id = os.environ["RUNPOD_ENDPOINT_ID"]
        api_key = os.environ["RUNPOD_API_KEY"]
        return cls(endpoint_id=endpoint_id, api_key=api_key)

    @property
    def base_url(self) -> str:
        return f"https://api.runpod.ai/v2/{self.endpoint_id}"

    def _headers(self) -> dict[str, str]:
        return {"Authorization": f"Bearer {self.api_key}", "Content-Type": "application/json"}

    def run_sync(self, input_payload: dict[str, Any]) -> dict[str, Any]:
        r = requests.post(
            f"{self.base_url}/runsync",
            headers=self._headers(),
            json={"input": input_payload},
            timeout=self.timeout_s,
        )
        r.raise_for_status()
        return r.json()

    def run_async(self, input_payload: dict[str, Any]) -> dict[str, Any]:
        r = requests.post(
            f"{self.base_url}/run",
            headers=self._headers(),
            json={"input": input_payload},
            timeout=min(self.timeout_s, 60),
        )
        r.raise_for_status()
        return r.json()

    def status(self, job_id: str) -> dict[str, Any]:
        r = requests.get(
            f"{self.base_url}/status/{job_id}",
            headers=self._headers(),
            timeout=min(self.timeout_s, 60),
        )
        r.raise_for_status()
        return r.json()
