"""
Dies ist eine Implementierung eines Koordinatensystem-Baums. 
Um zu verstehen, wie dieser Baum funktioniert, lest bitte den Test
`test_po_coordinate_system.py::test_calculate_relative_transform_complex_hierarchy`

Aufgaben:

1. Ist eine Instanz von `CoordinateSystem` ein Wert? Begründet eure Antwort.
   Falls nein: könnte man daraus einen Wert machen?
2. Versucht mit einer Kopie dieser Datei eine Implementierung, die werteorientiert ist. 
   Falls ihr keine Idee habt oder euer Ergebnis vergleichen wollt,
   schaut in `value_oriented/coordinate_system.py` nach.
3. Nehmt an, dass ihr aus verschiedenen Threads auf diesen Baum zugreifen müsst.
   Wie würdet ihr dies in der place-oriented Version lösen? Wie in der value-oriented?
   Versucht eine Implementierung und vergleicht den Aufwand.
"""
from dataclasses import dataclass, field
from typing import Dict, Optional
import numpy as np


@dataclass
class CoordinateSystem:
    """
    Place-oriented Koordinatensystem-Knoten.
    Jeder Knoten referenziert nur seinen Parent für hierarchische Navigation.
    """
    
    name: str
    transform_matrix: np.ndarray = field(default_factory=lambda: np.eye(4))
    parent: Optional['CoordinateSystem'] = None

    def set_parent(self, parent: Optional['CoordinateSystem']) -> None:
        """
        Setzt Parent-Koordinatensystem.
        """
        self.parent = parent

    def detach_from_parent(self) -> None:
        """
        Trennt Knoten vom Parent.
        """
        self.parent = None

    def set_transform_matrix(self, matrix: np.ndarray) -> None:
        """
        Setzt neue Transformationsmatrix.
        """
        self.transform_matrix = matrix.copy()

    def calculate_relative_transform(self, target: 'CoordinateSystem') -> Optional[np.ndarray]:
        """
        Berechnet Relativlage zu anderem Koordinatensystem.
        """
        if self == target:
            return np.eye(4)
        
        # Finde Pfad von self zur Root
        self_path = self._get_path_to_root()
        # Finde Pfad von target zur Root  
        target_path = target._get_path_to_root()
        
        # Finde gemeinsamen Ancestor
        common_ancestor = self._find_common_ancestor(self_path, target_path)
        if common_ancestor is None:
            return None  # Nicht im gleichen Baum
        
        try:
            # Transformation von self zum gemeinsamen Ancestor
            self_to_ancestor = self._transform_to_ancestor(common_ancestor)
            # Transformation von target zum gemeinsamen Ancestor
            target_to_ancestor = target._transform_to_ancestor(common_ancestor)
            
            # Relative Transformation: self -> ancestor -> target
            ancestor_to_target = np.linalg.inv(target_to_ancestor)
            return ancestor_to_target @ self_to_ancestor
            
        except np.linalg.LinAlgError:
            return None
    
    def _get_path_to_root(self) -> list['CoordinateSystem']:
        """Gibt Pfad von diesem Knoten zur Root zurück."""
        path = [self]
        current = self.parent
        while current is not None:
            path.append(current)
            current = current.parent
        return path
    
    def _find_common_ancestor(self, self_path: list['CoordinateSystem'], 
                             target_path: list['CoordinateSystem']) -> Optional['CoordinateSystem']:
        """Findet gemeinsamen Ancestor zweier Pfade."""
        # Verwende direkte Objektvergleiche statt Set (wegen unhashable dataclass)
        for target_node in target_path:
            for self_node in self_path:
                if target_node is self_node:
                    return target_node
        return None
    
    def _transform_to_ancestor(self, ancestor: 'CoordinateSystem') -> np.ndarray:
        """Berechnet Transformation von diesem Knoten zum Ancestor."""
        transform = np.eye(4)
        current = self
        
        while current != ancestor:
            if current.parent is None:
                raise ValueError("Ancestor nicht erreichbar")
            # Akkumuliere inverse Transformationen zum Parent
            transform = np.linalg.inv(current.transform_matrix) @ transform
            current = current.parent
        
        return transform