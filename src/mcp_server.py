import json
import os
import uuid
from datetime import datetime
from typing import Dict, List, Any, Optional

class MCPServer:
    """
    The MCP (Shared Cognitive Environment) Server.
    
    Responsibilities:
    - distinct from the Moderator (which handles process).
    - purely responsible for persistent memory and structured storage.
    - stores arguments, decisions, and conflicts.
    """

    def __init__(self, storage_dir: str = "data"):
        """
        Initialize the MCP Server with a storage directory.
        
        Args:
            storage_dir: content root for saving JSON records.
        """
        self.storage_dir = storage_dir
        self._ensure_storage()
        
        # In-memory storage for the current active session
        # In a real deployed version, this might be a database.
        self.current_session: Dict[str, Any] = {
            "session_id": str(uuid.uuid4()),
            "start_time": datetime.now().isoformat(),
            "arguments": [],
            "conflicts": [],
            "decisions": [],
            "minority_opinions": []
        }

    def _ensure_storage(self):
        """Creates the data directory if it doesn't exist."""
        if not os.path.exists(self.storage_dir):
            os.makedirs(self.storage_dir)

    def store_argument(self, agent_name: str, claim: str, evidence: str, risk_level: str) -> str:
        """
        Stores a structured argument from an agent.
        
        Args:
            agent_name: Name of the domain agent.
            claim: The core assertion.
            evidence: Supporting data or reasoning.
            risk_level: 'High', 'Medium', or 'Low'.
            
        Returns:
            The ID of the stored argument.
        """
        arg_id = str(uuid.uuid4())
        argument = {
            "id": arg_id,
            "type": "argument",
            "agent": agent_name,
            "claim": claim,
            "evidence": evidence,
            "risk_level": risk_level,
            "timestamp": datetime.now().isoformat()
        }
        self.current_session["arguments"].append(argument)
        # In a distributed system, we would force a write here,
        # but for this demo, we save at the end of the session.
        return arg_id

    def store_conflict(self, arg_id_1: str, arg_id_2: str, description: str):
        """
        Registers a conflict between two arguments.
        """
        conflict = {
            "type": "conflict",
            "argument_ids": [arg_id_1, arg_id_2],
            "description": description,
            "timestamp": datetime.now().isoformat()
        }
        self.current_session["conflicts"].append(conflict)

    def store_minority_opinion(self, agent_name: str, objection: str, revisit_condition: str):
        """
        Explicitly stores a minority opinion that was overruled.
        """
        record = {
            "type": "minority_opinion",
            "agent": agent_name,
            "objection": objection,
            "revisit_condition": revisit_condition,
            "timestamp": datetime.now().isoformat()
        }
        self.current_session["minority_opinions"].append(record)

    def store_decision(self, outcome: str, rationale: str, confidence: float, conditions: List[str]):
        """
        Stores the final consensus or ruling.
        """
        decision = {
            "type": "decision",
            "outcome": outcome,
            "rationale": rationale,
            "confidence": confidence,
            "conditions": conditions,
            "timestamp": datetime.now().isoformat()
        }
        self.current_session["decisions"].append(decision)

    def save_session(self) -> str:
        """
        Persists the entire session to a JSON file.
        Returns the filename.
        """
        session_id = self.current_session["session_id"]
        filename = f"session_{session_id}.json"
        filepath = os.path.join(self.storage_dir, filename)
        
        with open(filepath, 'w', encoding='utf-8') as f:
            json.dump(self.current_session, f, indent=4)
            
        return filepath

    def load_history(self) -> List[Dict]:
        """
        Loads past sessions to answer 'Have we done this before?'.
        """
        history = []
        if os.path.exists(self.storage_dir):
            for filename in os.listdir(self.storage_dir):
                if filename.endswith(".json"):
                    filepath = os.path.join(self.storage_dir, filename)
                    try:
                        with open(filepath, 'r', encoding='utf-8') as f:
                            history.append(json.load(f))
                    except json.JSONDecodeError:
                        continue
        return history
