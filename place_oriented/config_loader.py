"""
Dies ist eine Implementierung für das Einlesen und Verarbeiten eines obskuren
Textformates zur Beschreibung von Photovoltaik-Anlagen.

Um zu verstehen, wie dieser Wrapper funktioniert, lest bitte den Test 
`test_po_config_loader.py::test_unit_collection_parse_file`

Aufgaben:

1. Wie würdet ihr diesen Loader möglichst werteorientiert umbauen? Ihr müsst
   die öffentliche API `load_config` unverändert lassen! Versucht ein 
   Refactoring in einer Kopie dieser Datei.
   Falls ihr keine Idee habt oder euer Ergebnis vergleichen wollt,
   schaut in `value_oriented/config_loader.py` nach.
2. Ihr sollt eine Überprüfung einbauen, ob auch wirklich alle Eigenschaften
   jeder Unit in einer Textdatei gesetzt werden. Ansonsten ist sie ungültig.
   Vergleicht den Aufwand und die Komplexität für diese Erweiterung zwischen
   der place-oriented und der value-oriented Implementierung.
3. Nehmt an, dass neue Eigenschaften für Unit hinzukämen. Wie würdet ihr 
   jeweils in der place-oriented und in der value-oriented Version sicherstellen,
   dass ihr alle notwendigen Tests angepasst habt?
"""
from dataclasses import dataclass
from pathlib import Path
from typing import Optional


class Unit:
    """Repräsentiert eine einzelne PV-Anlage mit veränderbaren Eigenschaften."""
    
    def __init__(self, index: int):
        self.index = index

    def parse_line(self, line: str) -> None:
        """
        Parst eine Zeile und ändert die Eigenschaften der Unit direkt.
        Dies ist place-oriented, da der Zustand des Objekts verändert wird.
        """
        parts = line.strip().split()
        if len(parts) != 2:
            return
            
        command, value_str = parts
        
        try:
            value = float(value_str)
            if command == "AREA":
                self.area = value
            elif command == "MAX_VOLTAGE":
                self.voltage = value
        except ValueError:
            pass


@dataclass
class UnitCollection:
    """
    Sammlung von Units mit veränderbaren Aggregationswerten.
    Die Berechnungen verändern die internen Zustandsvariablen.
    """
    
    units: list[Unit]
    sum_area: float = 0.0
    avg_voltage: float = 0.0
    avg_area: float = 0.0

    def parse_file(self, filename: Path) -> None:
        """
        Liest die Datei und verändert dabei kontinuierlich den Zustand
        der Collection und ihrer Units. Place-oriented Ansatz.
        """
        current_unit: Optional[Unit] = None
        
        with filename.open() as f:
            for line in f:
                line = line.strip()
                if not line:
                    continue
                    
                if line.startswith("UNIT"):
                    try:
                        unit_index = int(line.split()[1])
                        current_unit = Unit(index=unit_index)
                        self.units.append(current_unit)
                    except (ValueError, IndexError):
                        pass
                elif current_unit is not None:
                    current_unit.parse_line(line)
        
        self._calculate_aggregates()

    def _calculate_aggregates(self) -> None:
        """
        Berechnet Summen und Durchschnitte und speichert sie als Zustand.
        Verändert die internen Variablen der Collection.
        """
        if not self.units:
            return
            
        self.sum_area = sum(unit.area for unit in self.units)
        
        count = len(self.units)
        self.avg_voltage = sum(unit.voltage for unit in self.units) / count
        self.avg_area = self.sum_area / count




def load_config(filename: Path) -> str:
    """
    Hauptfunktion zum Laden einer Konfigurationsdatei.
    Gibt eine formatierte Zusammenfassung der Statistiken zurück.
    """
    collection = UnitCollection(units=[])
    collection.parse_file(filename)
    
    return (f"Sum Area: {collection.sum_area:.2f}\n"
            f"Average Area: {collection.avg_area:.2f}\n"
            f"Average Voltage: {collection.avg_voltage:.2f}")