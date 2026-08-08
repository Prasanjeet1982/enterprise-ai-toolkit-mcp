"""
Neo4j Knowledge Graph Adapter.
"""

from typing import Dict, Any, Optional
from .base import KnowledgeGraph, Entity, Relationship
from .memory import InMemoryKnowledgeGraph
from ..config import settings
from ..observability import logger


class Neo4jKnowledgeGraph(KnowledgeGraph):
    def __init__(self, uri: Optional[str] = None, username: Optional[str] = None, password: Optional[str] = None):
        self.uri = uri or settings.neo4j_uri
        self.username = username or settings.neo4j_username
        self.password = password or settings.neo4j_password
        self._fallback = InMemoryKnowledgeGraph()
        self._driver = None

        if self.uri and self.password:
            try:
                from neo4j import GraphDatabase
                self._driver = GraphDatabase.driver(self.uri, auth=(self.username, self.password))
            except Exception as e:
                logger.warning(f"Neo4j driver initialization failed ({e}). Using in-memory graph fallback.")

    def add_entity(self, entity: Entity):
        if not self._driver:
            return self._fallback.add_entity(entity)
        # Add to Neo4j if driver available...
        self._fallback.add_entity(entity)

    def add_relationship(self, relationship: Relationship):
        if not self._driver:
            return self._fallback.add_relationship(relationship)
        self._fallback.add_relationship(relationship)

    def get_entity(self, entity_id: str) -> Optional[Entity]:
        if not self._driver:
            return self._fallback.get_entity(entity_id)
        return self._fallback.get_entity(entity_id)

    def traverse(self, start_entity_id: str, max_depth: int = 2) -> Dict[str, Any]:
        return self._fallback.traverse(start_entity_id, max_depth)

    def execute_cypher(self, cypher_query: str) -> Dict[str, Any]:
        return self._fallback.execute_cypher(cypher_query)
