"""T2: search-as-code interface for the director (experimental, offline-tested).

The director writes a small Python program over REngine's own discovery primitives instead
of making one tool call per search. See research/competitive-gap/T2-SEARCH-AS-CODE-AB-PROTOCOL.md."""
from .budget import Budget, BudgetExceeded, Limits, est_tokens            # noqa: F401
from .policy import PolicyError, check_program                           # noqa: F401
from .primitives import (BridgeCollector, EnginePrimitives, MemoryCollector,  # noqa: F401
                         PrimitiveError, Primitives, StaticPrimitives)
from .replaylog import LogWriter, ReplayMismatch, read_log, verify_chain  # noqa: F401
from .sandbox import ProgramResult, Sandbox, Workspace, replay            # noqa: F401
from .session import SacSession, skill_text                               # noqa: F401
