"""
Tests für place-oriented Koordinatensystem Implementation.
"""
import pytest
import numpy as np
from place_oriented.coordinate_system import CoordinateSystem


def test_coordinate_system_creation():
    """Test dass CoordinateSystem korrekt erstellt wird."""
    cs = CoordinateSystem("root")
    assert cs.name == "root"
    assert cs.parent is None
    assert np.array_equal(cs.transform_matrix, np.eye(4))


def test_parent_child_relationship():
    """Test Parent-Child Beziehung setup."""
    root = CoordinateSystem("root")
    child = CoordinateSystem("child")
    
    child.set_parent(root)
    assert child.parent == root


def test_detach_from_parent():
    """Test das Trennen von Parent."""
    root = CoordinateSystem("root")
    child = CoordinateSystem("child")
    
    child.set_parent(root)
    child.detach_from_parent()
    assert child.parent is None


def test_set_transform_matrix():
    """Test das Setzen einer Transformationsmatrix."""
    cs = CoordinateSystem("test")
    new_matrix = np.array([
        [1, 0, 0, 5],
        [0, 1, 0, 10], 
        [0, 0, 1, 15],
        [0, 0, 0, 1]
    ])
    
    cs.set_transform_matrix(new_matrix)
    assert np.array_equal(cs.transform_matrix, new_matrix)


def test_calculate_relative_transform_same_node():
    """Test Relativtransformation zum gleichen Knoten."""
    cs = CoordinateSystem("test")
    result = cs.calculate_relative_transform(cs)
    assert np.array_equal(result, np.eye(4))


def test_calculate_relative_transform_parent_child():
    """Test Relativtransformation zwischen Parent und Child."""
    root = CoordinateSystem("root")
    child = CoordinateSystem("child")
    
    # Child transformation: Translation um (1, 2, 3)
    child_transform = np.array([
        [1, 0, 0, 1],
        [0, 1, 0, 2],
        [0, 0, 1, 3], 
        [0, 0, 0, 1]
    ])
    child.set_transform_matrix(child_transform)
    child.set_parent(root)
    
    # Root zu Child transformation
    result = root.calculate_relative_transform(child)
    expected = child_transform  # parent zu child ist die child_transform matrix
    assert np.allclose(result, expected)
    
    # Child zu Root transformation
    result = child.calculate_relative_transform(root)
    expected = np.linalg.inv(child_transform)  # child zu parent ist inverse
    assert np.allclose(result, expected)


def test_calculate_relative_transform_siblings():
    """Test Relativtransformation zwischen Geschwister-Knoten."""
    root = CoordinateSystem("root")
    child1 = CoordinateSystem("child1")
    child2 = CoordinateSystem("child2")
    
    # Child1 transformation: Translation um (1, 0, 0)
    child1_transform = np.array([
        [1, 0, 0, 1],
        [0, 1, 0, 0],
        [0, 0, 1, 0],
        [0, 0, 0, 1]
    ])
    child1.set_transform_matrix(child1_transform)
    child1.set_parent(root)
    
    # Child2 transformation: Translation um (0, 2, 0)
    child2_transform = np.array([
        [1, 0, 0, 0],
        [0, 1, 0, 2],
        [0, 0, 1, 0],
        [0, 0, 0, 1]
    ])
    child2.set_transform_matrix(child2_transform)
    child2.set_parent(root)
    
    # Child1 zu Child2 transformation
    result = child1.calculate_relative_transform(child2)
    
    # Expected: child1 -> root -> child2
    # = inv(child1_transform) @ child2_transform
    expected = child2_transform @ np.linalg.inv(child1_transform)
    assert np.allclose(result, expected)


def test_calculate_relative_transform_different_trees():
    """Test dass None zurückgegeben wird für Knoten in verschiedenen Bäumen."""
    tree1_root = CoordinateSystem("tree1_root")
    tree2_root = CoordinateSystem("tree2_root")
    
    result = tree1_root.calculate_relative_transform(tree2_root)
    assert result is None


def test_calculate_relative_transform_complex_hierarchy():
    """Test Relativtransformation in komplexerer Hierarchie."""
    root = CoordinateSystem("root")
    parent = CoordinateSystem("parent")
    child = CoordinateSystem("child")
    grandchild = CoordinateSystem("grandchild")
    
    # Setup hierarchy: root -> parent -> child -> grandchild
    parent.set_parent(root)
    child.set_parent(parent)
    grandchild.set_parent(child)
    
    # Einfache Transformationen für Test
    parent.set_transform_matrix(np.array([
        [1, 0, 0, 1], [0, 1, 0, 0], [0, 0, 1, 0], [0, 0, 0, 1]
    ]))
    child.set_transform_matrix(np.array([
        [1, 0, 0, 0], [0, 1, 0, 1], [0, 0, 1, 0], [0, 0, 0, 1]
    ]))
    grandchild.set_transform_matrix(np.array([
        [1, 0, 0, 0], [0, 1, 0, 0], [0, 0, 1, 1], [0, 0, 0, 1]
    ]))
    
    # Root zu Grandchild
    result = root.calculate_relative_transform(grandchild)
    assert result is not None
    assert result.shape == (4, 4)
    
    # Grandchild zu Root  
    result2 = grandchild.calculate_relative_transform(root)
    assert result2 is not None
    assert result2.shape == (4, 4)
    
    # Sollten inverse voneinander sein
    assert np.allclose(result @ result2, np.eye(4))