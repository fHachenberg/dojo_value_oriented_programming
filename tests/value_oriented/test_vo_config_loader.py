"""Tests für den value-oriented config loader."""
from pathlib import Path
from tempfile import NamedTemporaryFile

from value_oriented.config_loader import Unit, UnitStats, parse_unit_data, calculate_stats, load_config


def test_unit_immutability():
    """Test dass Unit unveränderlich ist."""
    unit = Unit(index=1, area=25.0, voltage=400.0)
    
    assert unit == Unit(index=1, area=25.0, voltage=400.0)


def test_parse_unit_data():
    """Test dass parse_unit_data korrekt funktioniert."""
    lines = ["UNIT 1", "AREA 25.0", "MAX_VOLTAGE 400.0"]
    unit = parse_unit_data(lines)
    
    assert unit == Unit(index=1, area=25.0, voltage=400.0)


def test_calculate_stats():
    """Test dass calculate_stats korrekte Statistiken berechnet."""
    units = [
        Unit(index=1, area=20.0, voltage=300.0),
        Unit(index=2, area=30.0, voltage=500.0)
    ]
    
    stats = calculate_stats(units)
    
    assert stats == UnitStats(total_units=2, sum_area=50.0, avg_area=25.0, avg_voltage=400.0)


def test_load_config():
    """Test dass load_config Funktion arbeitet."""
    config_content = """UNIT 1
AREA 10.0
MAX_VOLTAGE 100.0"""
    
    with NamedTemporaryFile(mode='w', suffix='.txt', delete=False) as f:
        f.write(config_content)
        f.flush()
        
        result = load_config(Path(f.name))
    
    expected = ("Sum Area: 10.00\n"
                "Average Area: 10.00\n"
                "Average Voltage: 100.00")
    assert result == expected