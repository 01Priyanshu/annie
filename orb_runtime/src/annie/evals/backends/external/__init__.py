"""External-framework subprocess backends (Hermes Agent, OpenClaw)."""

from annie.evals.backends.external.hermes_agent import HermesBackend
from annie.evals.backends.external.openclaw import OpenClawBackend

__all__ = ["HermesBackend", "OpenClawBackend"]
