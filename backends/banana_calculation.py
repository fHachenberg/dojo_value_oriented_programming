"""
Place-oriented banana volume calculation backend.
Provides a global singleton library that maintains state per process.
"""
import math
from multiprocessing.managers import BaseManager


class BananaVolumeLibrary:
    """
    Simulierte place-oriented Basis-Bibliothek für Bananen-Volumen-Berechnung.
    Singleton: nur eine Instanz pro Python-Prozess.
    Kann nur eine Banane zur Zeit bearbeiten (globaler Zustand).
    """
    
    _instance = None
    
    def __new__(cls):
        """Singleton pattern: nur eine Instanz pro Prozess."""
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance._girth = 0.0
            cls._instance._length_set_already = False # Nur relevant für Aufgabe 3
            cls._instance._length = 0.0
            cls._instance._sharpness_factor = 1.0
            cls._instance._ellipsicity_factor = 1.0
        return cls._instance

    def set_banana_girth(self, girth: float) -> None:
        """Setzt den Umfang der aktuellen Banane."""
        # assert self._length_set_already, "Länge muss zuerst gesetzt werden!" # Nur relevant für Aufgabe 3
        self._girth = girth
        
    def set_banana_length(self, length: float) -> None:
        """Setzt die Länge der aktuellen Banane."""
        self._length = length
        self._length_set_already = True # Nur relevant für Aufgabe 3

    def set_banana_sharpness_factor(self, factor: float) -> None:
        """Setzt den Formfaktor der aktuellen Banane."""
        # assert self._length_set_already, "Länge muss zuerst gesetzt werden!" # Nur relevant für Aufgabe 3
        self._sharpness_factor = factor
        
    def set_banana_ellipsicity_factor(self, factor: float) -> None:
        """Setzt den Elliptizitätsfaktor der aktuellen Banane."""
        # assert self._length_set_already, "Länge muss zuerst gesetzt werden!" # Nur relevant für Aufgabe 3
        self._ellipsicity_factor = factor

    def calculate_banana_volume(self) -> float:
        """
        Berechnet das Volumen basierend auf den gesetzten Werten.
        """
        # Fake but deterministic calculation
        radius = self._girth / (2 * math.pi)
        volume = math.pi * (radius ** 2) * self._length * self._sharpness_factor
        
        # Apply ellipsicity factor (affects cross-sectional area)
        volume *= self._ellipsicity_factor
        
        # Add some fake complexity for "realism"
        complexity_factor = 1 + (self._girth * 0.01) + (self._length * 0.005)
        return volume * complexity_factor


# Global singleton instance for easy access
banana_library = BananaVolumeLibrary()


class BananaManager(BaseManager):
    """
    Multiprocessing Manager für shared BananaVolumeLibrary.
    Ermöglicht place-oriented Zugriff über Prozessgrenzen hinweg.
    """
    pass


def get_banana_library():
    """Factory function für Manager."""
    return BananaVolumeLibrary()


# Register die BananaVolumeLibrary beim Manager
BananaManager.register('BananaVolumeLibrary', get_banana_library)


def calculate_volume_in_subprocess(girth: float, length: float, sharpness_factor: float, ellipsicity_factor: float = 1.0) -> float:
    """
    Standalone Funktion für value-oriented multiprocessing.
    Wird in separatem Prozess mit pickled arguments ausgeführt.
    """
    # Neue Library-Instanz in diesem Subprocess
    lib = BananaVolumeLibrary()
    lib.set_banana_girth(girth)
    lib.set_banana_length(length) 
    lib.set_banana_sharpness_factor(sharpness_factor)
    lib.set_banana_ellipsicity_factor(ellipsicity_factor)
    return lib.calculate_banana_volume()
    
