"""
Value-oriented implementation of coordinate system tree.
Diese Implementierung beschreibt den ganzen Baum und identifiziert KS mit Indices.
"""
from dataclasses import dataclass, field
from typing import Dict, Optional
import numpy as np


@dataclass(frozen=True)
class CoordinateSystemTree:
    """
    Value-oriented Koordinatensystem-Baum.
    Repräsentiert kompletten Baum mit index-basierter Identifikation.
    """
    
    nodes: Dict[str, np.ndarray] = field(default_factory=dict)  # name -> transform_matrix
    parent_map: Dict[str, str] = field(default_factory=dict)   # child_name -> parent_name
    
    @classmethod
    def create_with_root(cls, root_name: str) -> 'CoordinateSystemTree':
        """Erstellt Baum mit Root-Knoten."""
        return cls(
            nodes={root_name: np.eye(4)},
            parent_map={}
        )
    
    def add_coordinate_system(self, parent_name: str, child_name: str, 
                             transform_matrix: Optional[np.ndarray] = None) -> Optional['CoordinateSystemTree']:
        """
        Fügt neues Koordinatensystem hinzu.
        Value-oriented: Erstellt neuen Baum mit hinzugefügtem Knoten.
        """
        if parent_name not in self.nodes or child_name in self.nodes:
            return None
        
        if transform_matrix is None:
            transform_matrix = np.eye(4)
        
        new_nodes = dict(self.nodes)
        new_nodes[child_name] = transform_matrix.copy()
        
        new_parent_map = dict(self.parent_map)
        new_parent_map[child_name] = parent_name
        
        return CoordinateSystemTree(
            nodes=new_nodes,
            parent_map=new_parent_map
        )
    
    def remove_coordinate_system(self, name: str) -> Optional['CoordinateSystemTree']:
        """
        Entfernt Koordinatensystem.
        Value-oriented: Erstellt neuen Baum ohne den Knoten.
        """
        if name not in self.nodes or name not in self.parent_map:
            return None  # Root oder nicht existent
        
        # Entferne Knoten und alle Kinder
        to_remove = {name}
        to_remove.update(self._get_all_descendants(name))
        
        new_nodes = {k: v for k, v in self.nodes.items() if k not in to_remove}
        new_parent_map = {k: v for k, v in self.parent_map.items() if k not in to_remove}
        
        return CoordinateSystemTree(
            nodes=new_nodes,
            parent_map=new_parent_map
        )
    
    def update_transform(self, name: str, new_transform: np.ndarray) -> Optional['CoordinateSystemTree']:
        """
        Aktualisiert Transformation.
        Value-oriented: Erstellt neuen Baum mit aktualisierter Matrix.
        """
        if name not in self.nodes:
            return None
        
        new_nodes = dict(self.nodes)
        new_nodes[name] = new_transform.copy()
        
        return CoordinateSystemTree(
            nodes=new_nodes,
            parent_map=self.parent_map
        )
    
    def calculate_relative_transform(self, from_name: str, to_name: str) -> Optional[np.ndarray]:
        """
        Berechnet Relativlage zwischen zwei Koordinatensystemen.
        Value-oriented: Einzige Berechnungsmethode am Baum.
        """
        if from_name not in self.nodes or to_name not in self.nodes:
            return None
        
        # Vereinfachte Berechnung - nur für direkte Parent-Child Beziehungen
        if self.parent_map.get(to_name) == from_name:
            # from ist parent von to
            return self.nodes[to_name]
        elif self.parent_map.get(from_name) == to_name:
            # to ist parent von from
            try:
                return np.linalg.inv(self.nodes[from_name])
            except np.linalg.LinAlgError:
                return None
        elif (from_name in self.parent_map and to_name in self.parent_map and 
              self.parent_map[from_name] == self.parent_map[to_name]):
            # Geschwister
            try:
                parent_to_to = self.nodes[to_name]
                parent_to_from = self.nodes[from_name]
                from_to_parent = np.linalg.inv(parent_to_from)
                return parent_to_to @ from_to_parent
            except np.linalg.LinAlgError:
                return None
        
        return None  # Komplexere Pfade nicht unterstützt
    
    def _get_all_descendants(self, name: str) -> set[str]:
        """Hilfsmethode um alle Nachkommen zu finden."""
        descendants = set()
        
        for child, parent in self.parent_map.items():
            if parent == name:
                descendants.add(child)
                descendants.update(self._get_all_descendants(child))
        
        return descendants