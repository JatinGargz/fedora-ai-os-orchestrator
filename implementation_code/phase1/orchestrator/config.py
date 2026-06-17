import os
import yaml
from typing import List, Dict, Any

class OrchestratorConfig:
    def __init__(self, checkpoint_dir: str, max_concurrent_tasks: int, default_timeout: int):
        self.checkpoint_dir = checkpoint_dir
        self.max_concurrent_tasks = max_concurrent_tasks
        self.default_timeout = default_timeout

class GatewayConfig:
    def __init__(self, url: str, timeout: int):
        self.url = url
        self.timeout = timeout

class AgentConfig:
    def __init__(self, name: str, endpoint: str, prefix: str, trust_level: int, capabilities: List[str]):
        self.name = name
        self.endpoint = endpoint
        self.prefix = prefix
        self.trust_level = trust_level
        self.capabilities = capabilities

class AppConfig:
    def __init__(self, orchestrator: OrchestratorConfig, gateway: GatewayConfig, agents: List[AgentConfig]):
        self.orchestrator = orchestrator
        self.gateway = gateway
        self.agents = agents

def load_config(config_path: str = None) -> AppConfig:
    if not config_path:
        config_path = os.path.join(os.path.dirname(__file__), "config.yaml")
    
    with open(config_path, "r") as f:
        data = yaml.safe_load(f)
        
    orch_data = data.get("orchestrator", {})
    orchestrator = OrchestratorConfig(
        checkpoint_dir=orch_data.get("checkpoint_dir", "/tmp/aios/orchestrator"),
        max_concurrent_tasks=orch_data.get("max_concurrent_tasks", 5),
        default_timeout=orch_data.get("default_timeout", 30)
    )
    
    gate_data = data.get("gateway", {})
    gateway = GatewayConfig(
        url=gate_data.get("url", "http://localhost:8000"),
        timeout=gate_data.get("timeout", 10)
    )
    
    agents = []
    for a in data.get("agents", []):
        agents.append(AgentConfig(
            name=a.get("name", ""),
            endpoint=a.get("endpoint", ""),
            prefix=a.get("prefix", ""),
            trust_level=a.get("trust_level", 0),
            capabilities=a.get("capabilities", [])
        ))
        
    return AppConfig(orchestrator, gateway, agents)
