"""Structural protocols for substituting fakes in place of AnnieSystem."""

from __future__ import annotations

from typing import TYPE_CHECKING, Any, List, Optional, Protocol

if TYPE_CHECKING:
    from annie.core.config import AnnieConfig
    from annie.core.events import EventBus
    from annie.engine._stubs import InferenceEngine
    from annie.security.capabilities import CapabilityPolicy
    from annie.sessions.session import SessionStore
    from annie.tools._stubs import BaseTool
    from annie.tools.storage._stubs import MemoryBackend
    from annie.traces.collector import TraceCollector
    from annie.traces.store import TraceStore


class OrchestratorDeps(Protocol):
    """Minimum surface of AnnieSystem that QueryOrchestrator depends on.

    Tests can satisfy this with a lightweight class — no need to construct
    the full AnnieSystem dataclass or materialize every subsystem.
    """

    config: AnnieConfig
    bus: EventBus
    engine: InferenceEngine
    engine_key: str
    model: str
    agent_name: str
    tools: List[BaseTool]
    memory_backend: Optional[MemoryBackend]
    capability_policy: Optional[CapabilityPolicy]
    rate_limiter: Optional[Any]
    session_store: Optional[SessionStore]
    trace_store: Optional[TraceStore]
    trace_collector: Optional[TraceCollector]  # written by _run_agent

    # Optional attribute (getattr with default) — declared for type clarity.
    _skill_few_shot_examples: Any
