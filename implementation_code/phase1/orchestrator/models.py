from dataclasses import dataclass, field
from enum import Enum
from typing import List, Optional, Dict, Any
import uuid, time

class TrustLevel(Enum):
    TRUST_0 = 0  # Silent, read-only
    TRUST_1 = 1  # Notification + undo
    TRUST_2 = 2  # Confirm/deny
    TRUST_3 = 3  # Modal + diff preview

class TaskStatus(Enum):
    PENDING = "pending"
    RUNNING = "running"
    COMPLETED = "completed"
    FAILED = "failed"
    CANCELLED = "cancelled"
    ROLLING_BACK = "rolling_back"

@dataclass
class AgentCapability:
    name: str               # e.g., "file_read", "package_install"
    mcp_prefix: str          # e.g., "linux", "github"
    required_trust: TrustLevel = TrustLevel.TRUST_0

@dataclass
class AgentDescriptor:
    agent_id: str            # e.g., "linux-mcp-001"
    name: str                # e.g., "Linux Agent"
    capabilities: List[AgentCapability] = field(default_factory=list)
    trust_level: TrustLevel = TrustLevel.TRUST_0
    endpoint: str = ""       # MCP backend URL
    healthy: bool = True

@dataclass
class AgentTask:
    task_id: str = field(default_factory=lambda: str(uuid.uuid4()))
    intent: str = ""                        # Human-readable description
    agent_id: str = ""                      # Which agent handles this
    method: str = ""                        # MCP method (e.g., "linux.install_package")
    params: Dict[str, Any] = field(default_factory=dict)
    depends_on: List[str] = field(default_factory=list)   # Task IDs this depends on
    status: TaskStatus = TaskStatus.PENDING
    result: Optional[Dict[str, Any]] = None
    required_trust: TrustLevel = TrustLevel.TRUST_0
    compensation: Optional[str] = None      # Rollback method name

@dataclass
class ExecutionPlan:
    plan_id: str = field(default_factory=lambda: str(uuid.uuid4()))
    original_intent: str = ""
    tasks: List[AgentTask] = field(default_factory=list)
    created_at: float = field(default_factory=time.time)
    status: TaskStatus = TaskStatus.PENDING

@dataclass
class TaskResult:
    task_id: str = ""
    success: bool = False
    output: Dict[str, Any] = field(default_factory=dict)
    error: Optional[str] = None
    duration_ms: float = 0.0
    audit_trail: List[str] = field(default_factory=list)
