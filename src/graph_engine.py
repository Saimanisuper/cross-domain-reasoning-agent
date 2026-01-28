from typing import List, Dict, Tuple

class ArgumentGraph:
    """
    Represents the reasoning as a graph, not text.
    Links claims -> support -> conflicts.
    """

    def __init__(self):
        self.nodes: Dict[str, Dict] = {}  # Map of ID -> Node Data
        self.edges: List[Dict] = []      # List of {source, target, type}
        self.conflicts: List[Dict] = []  # Explicit conflict records

    def add_node(self, node_id: str, data: Dict):
        """
        Adds a node (claim/argument) to the graph.
        """
        self.nodes[node_id] = data

    def add_edge(self, source_id: str, target_id: str, relationship: str):
        """
        Adds a directional relationship.
        e.g., A --supports--> B
        """
        self.edges.append({
            "source": source_id,
            "target": target_id,
            "type": relationship
        })

    def register_conflict(self, node_id_1: str, node_id_2: str, reason: str):
        """
        Explicitly marks two nodes as conflicting.
        """
        self.conflicts.append({
            "nodes": [node_id_1, node_id_2],
            "reason": reason
        })
        # Add bidirectional conflict edges
        self.add_edge(node_id_1, node_id_2, "conflicts_with")
        self.add_edge(node_id_2, node_id_1, "conflicts_with")

    def get_conflicts(self) -> List[Dict]:
        return self.conflicts

    def get_supporting_arguments(self, node_id: str) -> List[Dict]:
        """
        Finds arguments that support a specific node.
        """
        supporters = []
        for edge in self.edges:
            if edge["target"] == node_id and edge["type"] == "supports":
                supporters.append(self.nodes.get(edge["source"]))
        return supporters
