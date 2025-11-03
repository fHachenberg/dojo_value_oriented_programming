"""
Tests für value-oriented Koordinatensystem Implementation.
"""
import pytest
import numpy as np
from value_oriented.coordinate_system import CoordinateSystemTree


def test_coordinate_system_tree_creation():
    """Test dass CoordinateSystemTree korrekt erstellt wird."""
    tree = CoordinateSystemTree.create_with_root("root")
    assert "root" in tree.nodes
    assert np.array_equal(tree.nodes["root"], np.eye(4))
    assert len(tree.parent_map) == 0


def test_add_coordinate_system():
    """Test das Hinzufügen eines Koordinatensystems."""
    tree = CoordinateSystemTree.create_with_root("root")
    
    # Füge Child hinzu
    new_tree = tree.add_coordinate_system("root", "child")
    assert new_tree is not None
    assert "child" in new_tree.nodes
    assert new_tree.parent_map["child"] == "root"
    assert np.array_equal(new_tree.nodes["child"], np.eye(4))


def test_add_coordinate_system_with_transform():
    """Test das Hinzufügen eines Koordinatensystems mit Transformation."""
    tree = CoordinateSystemTree.create_with_root("root")
    
    transform = np.array([
        [1, 0, 0, 5],
        [0, 1, 0, 10], 
        [0, 0, 1, 15],
        [0, 0, 0, 1]
    ])
    
    new_tree = tree.add_coordinate_system("root", "child", transform)
    assert new_tree is not None
    assert np.array_equal(new_tree.nodes["child"], transform)


def test_add_coordinate_system_invalid_parent():
    """Test dass ungültiger Parent None zurückgibt."""
    tree = CoordinateSystemTree.create_with_root("root")
    
    new_tree = tree.add_coordinate_system("nonexistent", "child")
    assert new_tree is None


def test_add_duplicate_coordinate_system():
    """Test dass doppelte Namen None zurückgeben."""
    tree = CoordinateSystemTree.create_with_root("root")
    
    new_tree = tree.add_coordinate_system("root", "root")
    assert new_tree is None


def test_remove_coordinate_system():
    """Test das Entfernen eines Koordinatensystems."""
    tree = CoordinateSystemTree.create_with_root("root")
    tree = tree.add_coordinate_system("root", "child")
    
    new_tree = tree.remove_coordinate_system("child")
    assert new_tree is not None
    assert "child" not in new_tree.nodes
    assert "child" not in new_tree.parent_map


def test_remove_root_coordinate_system():
    """Test dass Root nicht entfernt werden kann."""
    tree = CoordinateSystemTree.create_with_root("root")
    
    new_tree = tree.remove_coordinate_system("root")
    assert new_tree is None


def test_remove_with_children():
    """Test dass Entfernen auch Kinder entfernt."""
    tree = CoordinateSystemTree.create_with_root("root")
    tree = tree.add_coordinate_system("root", "parent")
    tree = tree.add_coordinate_system("parent", "child")
    tree = tree.add_coordinate_system("child", "grandchild")
    
    # Entferne parent - sollte auch child und grandchild entfernen
    new_tree = tree.remove_coordinate_system("parent")
    assert new_tree is not None
    assert "parent" not in new_tree.nodes
    assert "child" not in new_tree.nodes
    assert "grandchild" not in new_tree.nodes
    assert "root" in new_tree.nodes


def test_update_transform():
    """Test das Aktualisieren einer Transformation."""
    tree = CoordinateSystemTree.create_with_root("root")
    tree = tree.add_coordinate_system("root", "child")
    
    new_transform = np.array([
        [1, 0, 0, 1],
        [0, 1, 0, 2],
        [0, 0, 1, 3], 
        [0, 0, 0, 1]
    ])
    
    new_tree = tree.update_transform("child", new_transform)
    assert new_tree is not None
    assert np.array_equal(new_tree.nodes["child"], new_transform)


def test_update_transform_nonexistent():
    """Test dass Update für nicht existierende Knoten None zurückgibt."""
    tree = CoordinateSystemTree.create_with_root("root")
    
    new_transform = np.eye(4)
    new_tree = tree.update_transform("nonexistent", new_transform)
    assert new_tree is None


def test_calculate_relative_transform_same_node():
    """Test Relativtransformation zum gleichen Knoten."""
    tree = CoordinateSystemTree.create_with_root("root")
    
    # Same node sollte nicht implementiert sein (gibt None zurück)
    result = tree.calculate_relative_transform("root", "root")
    assert result is None


def test_calculate_relative_transform_parent_child():
    """Test Relativtransformation zwischen Parent und Child."""
    tree = CoordinateSystemTree.create_with_root("root")
    
    # Child transformation: Translation um (1, 2, 3)
    child_transform = np.array([
        [1, 0, 0, 1],
        [0, 1, 0, 2],
        [0, 0, 1, 3], 
        [0, 0, 0, 1]
    ])
    
    tree = tree.add_coordinate_system("root", "child", child_transform)
    
    # Root zu Child transformation
    result = tree.calculate_relative_transform("root", "child")
    assert np.allclose(result, child_transform)
    
    # Child zu Root transformation
    result = tree.calculate_relative_transform("child", "root")
    expected = np.linalg.inv(child_transform)
    assert np.allclose(result, expected)


def test_calculate_relative_transform_siblings():
    """Test Relativtransformation zwischen Geschwister-Knoten."""
    tree = CoordinateSystemTree.create_with_root("root")
    
    # Child1 transformation: Translation um (1, 0, 0)
    child1_transform = np.array([
        [1, 0, 0, 1],
        [0, 1, 0, 0],
        [0, 0, 1, 0],
        [0, 0, 0, 1]
    ])
    tree = tree.add_coordinate_system("root", "child1", child1_transform)
    
    # Child2 transformation: Translation um (0, 2, 0)
    child2_transform = np.array([
        [1, 0, 0, 0],
        [0, 1, 0, 2],
        [0, 0, 1, 0],
        [0, 0, 0, 1]
    ])
    tree = tree.add_coordinate_system("root", "child2", child2_transform)
    
    # Child1 zu Child2 transformation
    result = tree.calculate_relative_transform("child1", "child2")
    
    # Expected: child1 -> root -> child2
    # = child2_transform @ inv(child1_transform)
    expected = child2_transform @ np.linalg.inv(child1_transform)
    assert np.allclose(result, expected)


def test_calculate_relative_transform_nonexistent():
    """Test dass None zurückgegeben wird für nicht existierende Knoten."""
    tree = CoordinateSystemTree.create_with_root("root")
    
    result = tree.calculate_relative_transform("root", "nonexistent")
    assert result is None
    
    result = tree.calculate_relative_transform("nonexistent", "root")
    assert result is None


def test_immutability():
    """Test dass der ursprüngliche Baum nicht verändert wird."""
    tree = CoordinateSystemTree.create_with_root("root")
    original_nodes_count = len(tree.nodes)
    
    # Füge Child hinzu
    new_tree = tree.add_coordinate_system("root", "child")
    
    # Original sollte unverändert sein
    assert len(tree.nodes) == original_nodes_count
    assert "child" not in tree.nodes
    
    # Neuer Baum sollte Child haben
    assert "child" in new_tree.nodes


def test_tree_consistency_after_operations():
    """Test dass Baum nach mehreren Operationen konsistent bleibt."""
    tree = CoordinateSystemTree.create_with_root("root")
    
    # Baue komplexe Hierarchie auf
    tree = tree.add_coordinate_system("root", "parent")
    tree = tree.add_coordinate_system("parent", "child1")
    tree = tree.add_coordinate_system("parent", "child2")
    
    assert len(tree.nodes) == 4
    assert len(tree.parent_map) == 3
    assert tree.parent_map["parent"] == "root"
    assert tree.parent_map["child1"] == "parent"
    assert tree.parent_map["child2"] == "parent"
    
    # Entferne einen Child
    new_tree = tree.remove_coordinate_system("child1")
    
    assert len(new_tree.nodes) == 3
    assert len(new_tree.parent_map) == 2
    assert "child1" not in new_tree.nodes
    assert "child2" in new_tree.nodes