from typing import List, Dict, Optional
import time

from agents.domain_agents import LegalAgent, EthicsAgent, EngineeringAgent, BusinessAgent
from mcp_server import MCPServer
from graph_engine import ArgumentGraph
from knowledge_base import DEBATES

class ModeratorAgent:
    """
    Moderator for the Scripted Reasoning Engine.
    Orchestrates the flow based on curated expert data.
    """

    def __init__(self, mcp_server: MCPServer):
        self.mcp = mcp_server
        self.graph = ArgumentGraph()
        
        # Initialize Domain Expert Agents
        self.experts = {
            "Legal Agent": LegalAgent(),
            "Ethics Agent": EthicsAgent(),
            "Engineering Agent": EngineeringAgent(),
            "Business Agent": BusinessAgent()
        }

    def run_process(self, user_question: str):
        """Runs the deterministic scripted flow for a known question."""
        
        # Match question in Knowledge Base
        debate_data = DEBATES.get(user_question)
        if not debate_data:
            print(f"\n[ERROR] Question not found in Scripted Engine: {user_question}")
            return None

        self._print_header("SCRIPTED REASONING ENGINE")
        
        # 1. Initialization
        print(f"\nSTEP 1 & 2: Loading Curated Expert Analysis\n")
        
        # 2. Sequential Analysis
        all_claims = []
        for analysis in debate_data["analysis"]:
            agent_name = analysis["agent"]
            agent = self.experts.get(agent_name)
            
            print(f"┌─ [{agent_name}]")
            print(f"│  Claim: {analysis['claim']}")
            print(f"│  Evidence: {analysis['evidence']}")
            print(f"└─ Risk: {analysis['risk']}\n")
            
            # Store in MCP & Graph
            arg_id = self.mcp.store_argument(
                agent_name, analysis["claim"], analysis["evidence"], analysis["risk"]
            )
            node_data = {**analysis, "id": arg_id}
            self.graph.add_node(arg_id, node_data)
            all_claims.append(node_data)
            time.sleep(0.5)

        # 3. Targeted Debates
        print(f"\nSTEP 3 & 4: Recorded Expert Rebuttals\n")
        for item in debate_data["debate"]:
            print(f"⚡ [{item['from']}] → [{item['to']}]")
            print(f"   Challenge: {item['challenge']}")
            print(f"   Reason: {item['reason']}\n")
            
            # Find target node
            target_node_id = next((c["id"] for c in all_claims if c["agent"] == item["to"]), None)
            
            # Store rebuttal
            chal_id = self.mcp.store_argument(item["from"], item["challenge"], item["reason"], "Medium")
            self.graph.add_node(chal_id, {"agent": item["from"], "claim": item["challenge"], "evidence": item["reason"]})
            
            if target_node_id:
                self.graph.register_conflict(chal_id, target_node_id, item["reason"])
                self.mcp.store_conflict(chal_id, target_node_id, item["reason"])
            time.sleep(0.8)

        # 4. Final Synthesis
        print(f"\nSTEP 5 & 6: Outcome Synthesis\n")
        conflicts = self.graph.get_conflicts()
        synth = debate_data["synthesis"]
        
        print(f"┌─ OUTCOME: {synth['outcome']}")
        print(f"│  Confidence: {synth['confidence']:.0%}")
        print(f"│  Rationale: {synth['rationale']}")
        print(f"└─ Conditions: {', '.join(synth['conditions'])}\n")

        self.mcp.store_decision(synth["outcome"], synth["rationale"], synth["confidence"], synth["conditions"])
        
        # 5. Persist
        filepath = self.mcp.save_session()
        print(f"✓ Reasoning preserved to: {filepath}")
        
        self._print_footer()
        return synth

    def _print_header(self, title: str):
        print(f"\n{'='*70}\n{title:^70}\n{'='*70}")

    def _print_footer(self):
        print(f"\n{'='*70}\n{'PROCESS COMPLETE':^70}\n{'='*70}\n")
