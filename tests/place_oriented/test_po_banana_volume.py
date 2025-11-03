"""Tests für place-oriented banana volume implementation."""
import pytest
from place_oriented.banana_volume import BananaVolumeProxy


def test_banana_volume_proxy():
    """Test BananaVolumeProxy funktioniert korrekt mit echtem multiprocessing."""
    proxy = BananaVolumeProxy()
    
    try:
        proxy.set_banana_girth(10.0)
        proxy.set_banana_length(20.0)
        proxy.set_banana_sharpness_factor(1.5)
        
        volume = proxy.calculate_banana_volume()
        
        # Volumen sollte positiv sein
        assert volume > 0
        
    finally:
        # Cleanup ist wichtig bei multiprocessing
        proxy.cleanup()


def test_banana_volume_proxy_state_management():
    """Test dass Proxy lokalen und Remote-Zustand korrekt verwaltet."""
    proxy = BananaVolumeProxy()
    
    try:
        # Setze verschiedene Parameter
        proxy.set_banana_girth(8.0)
        proxy.set_banana_length(16.0)
        proxy.set_banana_sharpness_factor(1.0)
        
        volume1 = proxy.calculate_banana_volume()
        
        # Ändere Parameter
        proxy.set_banana_girth(12.0)
        proxy.set_banana_length(24.0)
        
        volume2 = proxy.calculate_banana_volume()
        
        # Größere Banane sollte größeres Volumen haben
        assert volume2 > volume1
        
    finally:
        proxy.cleanup()


def test_banana_volume_proxy_multiple_instances():
    """Test dass mehrere Proxy-Instanzen unabhängig funktionieren."""
    proxy1 = BananaVolumeProxy()
    proxy2 = BananaVolumeProxy()
    
    try:
        # Verschiedene Parameter für beide Proxies
        proxy1.set_banana_girth(5.0)
        proxy1.set_banana_length(10.0)
        
        proxy2.set_banana_girth(10.0)
        proxy2.set_banana_length(20.0)
        
        volume1 = proxy1.calculate_banana_volume()
        volume2 = proxy2.calculate_banana_volume()
        
        # Sollten unterschiedlich sein
        assert volume1 != volume2
        assert volume2 > volume1
        
    finally:
        proxy1.cleanup()
        proxy2.cleanup()