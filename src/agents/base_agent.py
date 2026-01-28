from abc import ABC, abstractmethod
from typing import Dict, List, Optional

class BaseAgent(ABC):
    """
    Abstract base class for all Domain Agents.
    Enforces the structure that every agent must implement:
    1. A way to 'think' about a problem independently.
    2. A way to 'challenge' or respond to other agents.
    """

    def __init__(self, name: str):
        self.name = name

    @abstractmethod
    def think(self, context: str) -> Dict[str, str]:
        """
        Analyze the context and return a structured argument.
        
        Args:
            context: The question or problem statement.
            
        Returns:
            A dictionary containing:
            - claim: The main assertion.
            - evidence: Supporting reasoning.
            - risk_level: Assessment of risk (High/Medium/Low).
        """
        pass

    @abstractmethod
    def challenge(self, other_claims: List[Dict], context: str = "") -> List[Dict]:
        """
        Review claims from other agents and offer challenges or support.
        
        Args:
            other_claims: A list of arguments from other agents.
            context: The original question being debated (for context-aware challenges).
            
        Returns:
            A list of challenge dictionaries containing:
            - target_agent: Who is being challenged.
            - counter_claim: The rebuttal.
            - reason: Why the challenge is being made.
        """
        pass
