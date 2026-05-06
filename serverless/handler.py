import os
from typing import Any

import runpod
import torch


def _gpu_sum(ints: list[int]) -> int:
    if not torch.cuda.is_available():
        raise RuntimeError("CUDA is not available")
    t = torch.tensor(ints, dtype=torch.int64, device="cuda")
    return int(t.sum().item())

def _cpu_sum(ints: list[int]) -> int:
    t = torch.tensor(ints, dtype=torch.int64, device="cpu")
    return int(t.sum().item())


def handler(job: dict[str, Any]) -> dict[str, Any]:
    job_input = job.get("input") or {}
    fn = job_input.get("fn", "tst")
    if fn != "tst":
        raise ValueError(f"Unknown fn: {fn}")

    ints = job_input.get("ints")
    if not isinstance(ints, list) or not all(isinstance(x, int) for x in ints):
        raise ValueError("ints must be a list[int]")

    allow_cpu = bool(job_input.get("allow_cpu", False))
    if torch.cuda.is_available():
        s = _gpu_sum(ints)
        device = torch.cuda.get_device_name(0)
    else:
        if not allow_cpu:
            raise RuntimeError("CUDA is not available and allow_cpu is false")
        s = _cpu_sum(ints)
        device = "cpu"
    return {
        "fn": "tst",
        "sum": s,
        "count": len(ints),
        "device": device,
        "cuda_visible_devices": os.environ.get("CUDA_VISIBLE_DEVICES"),
    }


if __name__ == "__main__":
    runpod.serverless.start({"handler": handler})
