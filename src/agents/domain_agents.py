from typing import Dict, List, Any

class BaseAgent:
    """Standard base for scripted agents."""
    def __init__(self, name: str):
        self.name = name

    def get_analysis(self, debate_data: Dict[str, Any]) -> Dict[str, str]:
        """Extracts the agent's pre-scripted analysis from the knowledge base."""
        for item in debate_data.get("analysis", []):
            if item["agent"] == self.name:
                return item
        return {}

class LegalAgent(BaseAgent):
    def __init__(self):
        super().__init__("Legal Agent")

class EthicsAgent(BaseAgent):
    def __init__(self):
        super().__init__("Ethics Agent")

class EngineeringAgent(BaseAgent):
    def __init__(self):
        super().__init__("Engineering Agent")

class BusinessAgent(BaseAgent):
    def __init__(self):
        super().__init__("Business Agent")
