"""
In-Memory Knowledge Graph implementation with graph traversal and Cypher simulation.
"""

from typing import Dict, Any, List, Optional
from .base import KnowledgeGraph, Entity, Relationship


class InMemoryKnowledgeGraph(KnowledgeGraph):
    def __init__(self):
        self.entities: Dict[str, Entity] = {}
        self.relationships: List[Relationship] = []

    def add_entity(self, entity: Entity):
        self.entities[entity.id] = entity

    def add_relationship(self, relationship: Relationship):
        self.relationships.append(relationship)

    def get_entity(self, entity_id: str) -> Optional[Entity]:
        return self.entities.get(entity_id)

    def traverse(self, start_entity_id: str, max_depth: int = 2) -> Dict[str, Any]:
        if start_entity_id not in self.entities:
            return {"nodes": [], "edges": [], "error": f"Entity {start_entity_id} not found"}

        visited_nodes = {start_entity_id: self.entities[start_entity_id]}
        visited_edges: List[Relationship] = []

        current_frontier = [start_entity_id]

        for _ in range(max_depth):
            next_frontier = []
            for node_id in current_frontier:
                for rel in self.relationships:
                    if rel.source_id == node_id and rel.target_id in self.entities:
                        if rel.target_id not in visited_nodes:
                            visited_nodes[rel.target_id] = self.entities[rel.target_id]
                            next_frontier.append(rel.target_id)
                        visited_edges.append(rel)
                    elif rel.target_id == node_id and rel.source_id in self.entities:
                        if rel.source_id not in visited_nodes:
                            visited_nodes[rel.source_id] = self.entities[rel.source_id]
                            next_frontier.append(rel.source_id)
                        visited_edges.append(rel)
            current_frontier = next_frontier

        return {
            "nodes": [
                {"id": n.id, "name": n.name, "type": n.type, "properties": n.properties}
                for n in visited_nodes.values()
            ],
            "edges": [
                {
                    "source": r.source_id,
                    "target": r.target_id,
                    "relation": r.relation_type,
                    "properties": r.properties,
                }
                for r in visited_edges
            ],
        }

    def execute_cypher(self, cypher_query: str) -> Dict[str, Any]:
        """Validates and executes Cypher simulation over in-memory nodes/edges."""
        query_upper = cypher_query.upper().strip()
        if "DELETE" in query_upper or "DROP" in query_upper:
            return {
                "success": False,
                "error": "Destructive Cypher query forbidden in read-only graph",
            }

        # Return simulated Cypher match result
        matching_nodes = list(self.entities.values())[:5]
        return {
            "success": True,
            "query": cypher_query,
            "result_count": len(matching_nodes),
            "nodes": [
                {"id": n.id, "name": n.name, "type": n.type, "properties": n.properties}
                for n in matching_nodes
            ],
            "edges": [
                {
                    "source": r.source_id,
                    "target": r.target_id,
                    "relation": r.relation_type,
                }
                for r in self.relationships[:5]
            ],
        }
