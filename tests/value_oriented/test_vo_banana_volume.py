"""Tests für value-oriented banana volume implementation."""
import pytest
from value_oriented.banana_volume import BananaSpec, BananaCalculationBackend, calculate_banana_volume_pure, calculate_banana_volume_subprocess, calculate_banana_volume_subprocess_async


def test_banana_spec_creation():
    """Test BananaSpec kann korrekt erstellt werden."""
    spec = BananaSpec(girth=10.0, length=20.0, sharpness_factor=1.5)
    
    assert spec == BananaSpec(girth=10.0, length=20.0, sharpness_factor=1.5)


def test_banana_spec_validation():
    """Test BananaSpec Validierung funktioniert."""
    # Gültige Specs sollten funktionieren
    BananaSpec(girth=5.0, length=10.0)
    
    # Ungültige Werte sollten Fehler werfen
    with pytest.raises(ValueError):
        BananaSpec(girth=0.0, length=10.0)
    
    with pytest.raises(ValueError):
        BananaSpec(girth=10.0, length=0.0)
    
    with pytest.raises(ValueError):
        BananaSpec(girth=10.0, length=20.0, sharpness_factor=0.0)


def test_banana_calculation_backend_integration():
    """Test BananaCalculationBackend Interface funktioniert."""
    volume = BananaCalculationBackend.calculate_volume(10.0, 20.0, 1.0)
    
    assert volume > 0
    
    # Größere Werte sollten größeres Volumen ergeben
    volume2 = BananaCalculationBackend.calculate_volume(20.0, 40.0, 1.0)
    assert volume2 > volume


def test_calculate_banana_volume_pure():
    """Test pure function interface."""
    spec = BananaSpec(girth=10.0, length=20.0, sharpness_factor=1.2)
    
    volume = calculate_banana_volume_pure(spec)
    
    assert volume > 0


def test_calculate_banana_volume_subprocess():
    """Test echtes multiprocessing mit automatischem pickling."""
    spec = BananaSpec(girth=8.0, length=15.0, sharpness_factor=0.8)
    
    volume = calculate_banana_volume_subprocess(spec)
    
    assert volume > 0
    
    # Sollte gleiches Ergebnis wie pure function geben
    pure_volume = calculate_banana_volume_pure(spec)
    assert volume == pure_volume


def test_calculate_banana_volume_subprocess_async():
    """Test asynchrones multiprocessing."""
    spec = BananaSpec(girth=6.0, length=12.0, sharpness_factor=1.3)
    
    volume = calculate_banana_volume_subprocess_async(spec)
    
    assert volume > 0
    
    # Sollte gleiches Ergebnis wie synchrone Version geben
    sync_volume = calculate_banana_volume_subprocess(spec)
    assert volume == sync_volume


def test_consistency_with_backend():
    """Test dass alle Interfaces konsistente Ergebnisse liefern."""
    spec = BananaSpec(girth=12.0, length=24.0, sharpness_factor=1.1)
    
    volume1 = calculate_banana_volume_pure(spec)
    volume2 = BananaCalculationBackend.calculate_volume_from_spec(spec)
    volume3 = BananaCalculationBackend.calculate_volume(12.0, 24.0, 1.1)
    volume4 = calculate_banana_volume_subprocess(spec)
    
    assert volume1 == volume2 == volume3 == volume4