"""
Value-oriented implementation of a config loader for photovoltaic units.
Diese Implementierung erstellt neue Werte anstatt bestehende zu verändern.
"""
from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class Unit:
    """
    Unveränderliche Repräsentation einer PV-Anlage.
    Alle Eigenschaften sind nach der Erstellung konstant.
    """
    
    index: int
    area: float = 0.0
    voltage: float = 0.0


@dataclass(frozen=True)
class UnitStats:
    """
    Unveränderliche Sammlung von Statistiken über Units.
    Wird als Wert berechnet und zurückgegeben, nicht als Zustand gespeichert.
    """
    
    total_units: int
    sum_area: float
    avg_area: float
    avg_voltage: float


def parse_unit_data(lines: list[str]) -> Unit:
    """
    Erstellt eine neue Unit aus einer Liste von Konfigurationszeilen.
    Gibt einen neuen, unveränderlichen Wert zurück.
    """
    unit_index = 0
    area = 0.0
    voltage = 0.0
    
    for line in lines:
        parts = line.strip().split()
        if len(parts) != 2:
            continue
            
        command, value_str = parts
        
        try:
            if command == "UNIT":
                unit_index = int(value_str)
            elif command == "AREA":
                area = float(value_str)
            elif command == "MAX_VOLTAGE":
                voltage = float(value_str)
        except ValueError:
            continue
    
    return Unit(index=unit_index, area=area, voltage=voltage)


def parse_config_file(filename: Path) -> list[Unit]:
    """
    Liest eine Konfigurationsdatei und gibt eine Liste von Units zurück.
    Erstellt neue Werte anstatt bestehende Objekte zu verändern.
    """
    units = []
    current_unit_lines = []
    
    with filename.open() as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
                
            if line.startswith("UNIT") and current_unit_lines:
                # Erstelle Unit aus vorherigen Zeilen
                unit = parse_unit_data(current_unit_lines)
                units.append(unit)
                current_unit_lines = [line]
            else:
                current_unit_lines.append(line)
        
        # Verarbeite letzte Unit
        if current_unit_lines:
            unit = parse_unit_data(current_unit_lines)
            units.append(unit)
    
    return units


def calculate_stats(units: list[Unit]) -> UnitStats:
    """
    Berechnet Statistiken aus einer Liste von Units.
    Gibt einen neuen Wert zurück anstatt Zustand zu verändern.
    """
    if not units:
        return UnitStats(0, 0.0, 0.0, 0.0)
    
    count = len(units)
    sum_area = sum(unit.area for unit in units)
    sum_voltage = sum(unit.voltage for unit in units)
    
    return UnitStats(
        total_units=count,
        sum_area=sum_area,
        avg_area=sum_area / count,
        avg_voltage=sum_voltage / count
    )


def load_config(filename: Path) -> str:
    """
    Hauptfunktion zum Laden einer Konfigurationsdatei.
    Gibt eine formatierte Zusammenfassung der Statistiken zurück.
    """
    units = parse_config_file(filename)
    stats = calculate_stats(units)
    
    return (f"Sum Area: {stats.sum_area:.2f}\n"
            f"Average Area: {stats.avg_area:.2f}\n"
            f"Average Voltage: {stats.avg_voltage:.2f}")