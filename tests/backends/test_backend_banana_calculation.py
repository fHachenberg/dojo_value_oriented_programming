"""Tests für banana_calculation backend."""
import pytest
from backends.banana_calculation import (
    BananaVolumeLibrary, 
    banana_library, 
    BananaManager,
    calculate_volume_in_subprocess
)


def test_banana_volume_library_singleton():
    """Test dass BananaVolumeLibrary ein Singleton ist."""
    lib1 = BananaVolumeLibrary()
    lib2 = BananaVolumeLibrary()
    
    assert lib1 is lib2
    
    # Auch die globale Instanz sollte dieselbe sein
    assert lib1 is banana_library


def test_banana_library_state_changes():
    """Test dass Library Zustandsänderungen korrekt verwaltet."""
    banana_library.set_banana_girth(5.0)
    banana_library.set_banana_length(10.0) 
    banana_library.set_banana_sharpness_factor(1.0)
    
    volume1 = banana_library.calculate_banana_volume()
    
    # Größere Banane sollte größeres Volumen haben
    banana_library.set_banana_girth(10.0)
    banana_library.set_banana_length(20.0)
    
    volume2 = banana_library.calculate_banana_volume()
    
    assert volume2 > volume1


def test_banana_library_shared_state():
    """Test dass alle Instanzen denselben Zustand teilen."""
    lib1 = banana_library
    lib2 = BananaVolumeLibrary()
    
    assert lib1 is lib2
    
    # Zustand sollte geteilt werden
    lib1.set_banana_girth(15.0)
    lib1.set_banana_length(25.0)
    
    volume1 = lib1.calculate_banana_volume()
    volume2 = lib2.calculate_banana_volume()
    
    assert volume1 == volume2


def test_banana_library_calculation():
    """Test dass die Volumenberechnung deterministisch ist."""
    lib = BananaVolumeLibrary()
    
    lib.set_banana_girth(10.0)
    lib.set_banana_length(20.0)
    lib.set_banana_sharpness_factor(1.5)
    
    volume1 = lib.calculate_banana_volume()
    volume2 = lib.calculate_banana_volume()
    
    # Sollte deterministisch sein
    assert volume1 == volume2
    assert volume1 > 0


def test_calculate_volume_in_subprocess_function():
    """Test der standalone subprocess Funktion."""
    volume = calculate_volume_in_subprocess(12.0, 24.0, 1.2)
    
    assert volume > 0
    
    # Sollte deterministisch sein
    volume2 = calculate_volume_in_subprocess(12.0, 24.0, 1.2)
    assert volume == volume2


def test_banana_manager_registration():
    """Test dass BananaManager korrekt registriert ist."""
    # Test dass die Registration funktioniert (keine Exception)
    try:
        manager = BananaManager()
        # Sollte erfolgreich sein
        assert True
    except Exception:
        pytest.fail("BananaManager registration failed")


def test_banana_library_parameter_validation():
    """Test Verhalten bei verschiedenen Parameterwerten."""
    lib = BananaVolumeLibrary()
    
    # Normale Werte
    lib.set_banana_girth(5.0)
    lib.set_banana_length(10.0)
    lib.set_banana_sharpness_factor(1.0)
    volume_normal = lib.calculate_banana_volume()
    
    # Sehr kleine Werte
    lib.set_banana_girth(0.1)
    lib.set_banana_length(0.1)
    lib.set_banana_sharpness_factor(0.1)
    volume_small = lib.calculate_banana_volume()
    
    # Sehr große Werte
    lib.set_banana_girth(100.0)
    lib.set_banana_length(200.0)
    lib.set_banana_sharpness_factor(2.0)
    volume_large = lib.calculate_banana_volume()
    
    assert volume_small < volume_normal < volume_large