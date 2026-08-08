"""
Base Abstract Class for Knowledge Graph Providers.
"""

from abc import ABC, abstractmethod
from dataclasses import dataclass, field
from typing import Dict, Any, List, Optional


@dataclass
class Entity:
    id: str
    name: str
    type: str  # e.g. Customer, Account, Policy, Regulation
    properties: Dict[str, Any] = field(default_factory=dict)


@dataclass
class Relationship:
    source_id: str
    target_id: str
    relation_type: str  # e.g. OWNS, OWES, SUBJECT_TO, GOVERNED_BY
    properties: Dict[str, Any] = field(default_factory=dict)


class KnowledgeGraph(ABC):
    @abstractmethod
    def add_entity(self, entity: Entity):
        pass

    @abstractmethod
    def add_relationship(self, relationship: Relationship):
        pass

    @abstractmethod
    def get_entity(self, entity_id: str) -> Optional[Entity]:
        pass

    @abstractmethod
    def traverse(self, start_entity_id: str, max_depth: int = 2) -> Dict[str, Any]:
        pass

    @abstractmethod
    def execute_cypher(self, cypher_query: str) -> Dict[str, Any]:
        pass
