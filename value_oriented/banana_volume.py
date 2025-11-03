"""
Value-oriented implementation of a banana volume calculation wrapper.
Diese Implementierung überträgt alle Parameter als unveränderliche Werte.
"""
from dataclasses import dataclass
import multiprocessing as mp
from backends.banana_calculation import banana_library, calculate_volume_in_subprocess


@dataclass(frozen=True)
class BananaSpec:
    """
    Unveränderliche Bananen-Spezifikation.
    Value-oriented: alle Daten unveränderlich in einem Objekt.
    """
    
    girth: float
    length: float
    sharpness_factor: float = 1.0
    
    def __post_init__(self):
        """Validierung der Eingabewerte."""
        if self.girth <= 0:
            raise ValueError("Girth muss positiv sein")
        if self.length <= 0:
            raise ValueError("Length muss positiv sein")
        if self.sharpness_factor <= 0:
            raise ValueError("Form factor muss positiv sein")


class BananaCalculationBackend:
    """
    Value-oriented wrapper für die place-oriented Basis-Bibliothek.
    Kapselt Zustandsmanagement und bietet pure Funktionen.
    """
    
    @staticmethod
    def calculate_volume(girth: float, length: float, sharpness_factor: float = 1.0) -> float:
        """
        Value-oriented Interface für place-oriented Backend.
        Setzt temporär Zustand und gibt Ergebnis zurück.
        """
        # Temporär den globalen Zustand setzen
        banana_library.set_banana_girth(girth)
        banana_library.set_banana_length(length)
        banana_library.set_banana_sharpness_factor(sharpness_factor)
        
        # Berechnung durchführen
        return banana_library.calculate_banana_volume()
    
    @staticmethod
    def calculate_volume_from_spec(spec: BananaSpec) -> float:
        """
        Berechnet Volumen aus BananaSpec.
        Value-oriented Interface für unveränderliche Datenstrukturen.
        """
        return BananaCalculationBackend.calculate_volume(
            spec.girth, spec.length, spec.sharpness_factor
        )


def calculate_banana_volume_pure(spec: BananaSpec) -> float:
    """
    Reine Funktion zur Bananen-Volumen-Berechnung.
    Eingabe -> Ausgabe ohne sichtbare Seiteneffekte.
    """
    return BananaCalculationBackend.calculate_volume_from_spec(spec)


def calculate_banana_volume_subprocess(spec: BananaSpec) -> float:
    """
    Value-oriented Wrapper für echte Subprozess-Berechnung.
    Nimmt unveränderliche Spezifikation und gibt Ergebnis zurück.
    Nutzt multiprocessing mit automatischem pickling.
    """
    with mp.Pool(processes=1) as pool:
        # BananaSpec wird automatisch gepickelt/unpickelt
        result = pool.apply(
            calculate_volume_in_subprocess,
            (spec.girth, spec.length, spec.sharpness_factor)
        )
        return result


def calculate_banana_volume_subprocess_async(spec: BananaSpec) -> float:
    """
    Asynchrone Variante der Subprozess-Berechnung.
    Demonstriert value-oriented Parallelisierung.
    """
    with mp.Pool(processes=1) as pool:
        result = pool.apply_async(
            calculate_volume_in_subprocess,
            (spec.girth, spec.length, spec.sharpness_factor)
        )
        return result.get()


