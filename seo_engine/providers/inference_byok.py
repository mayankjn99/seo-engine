"""Mock-only BYOK boundary; live transport remains unavailable until enforceable.

Uses the engine's existing result validator; no SDK or network dependency is added.
"""
from __future__ import annotations

import json
import os
from typing import Any, Callable

from seo_engine.inference import finalize_result, task_prompt


def infer_mock(task: dict[str, Any], *, transport: Callable[..., str],
               key_env: str, scope_approved: bool, cost_approved: bool,
               sharing_approved: bool, max_calls: int, max_tokens: int,
               max_cost_usd: float, timeout_seconds: float, retries: int = 0) -> dict[str, Any]:
    """Run one injected test transport; never supply a live network transport.

    A real provider cannot be safely enabled here: external billing, input token
    counting and transport deadlines cannot be enforced by this mock boundary.
    """
    if not all((scope_approved is True, cost_approved is True, sharing_approved is True)):
        raise ValueError('scope, cost and sharing authorization required')
    if (type(max_calls) is not int or max_calls != 1 or type(max_tokens) is not int
            or not 1 <= max_tokens <= 1024 or type(retries) is not int or retries != 0
            or not isinstance(max_cost_usd, (int, float)) or isinstance(max_cost_usd, bool)
            or not 0 < max_cost_usd <= 1 or not isinstance(timeout_seconds, (int, float))
            or isinstance(timeout_seconds, bool) or not 0 < timeout_seconds <= 30):
        raise ValueError('invalid budget')
    if not isinstance(key_env, str) or not key_env or not os.environ.get(key_env):
        raise ValueError('credential unavailable')
    # Deliberately require an explicitly marked test double. This is not a
    # security boundary for hostile Python callers; the API is mock-only.
    if getattr(transport, 'mock_only', False) is not True:
        raise ValueError('live transport unavailable')
    prompt = task_prompt(task)
    try:
        raw = transport(json.dumps({"prompt": prompt, "task": task}, allow_nan=False), max_tokens=max_tokens,
                        timeout=timeout_seconds)
        result = json.loads(raw)
    except (ValueError, TypeError, TimeoutError) as exc:
        raise ValueError('mock inference failed') from exc
    return finalize_result(task, result)
