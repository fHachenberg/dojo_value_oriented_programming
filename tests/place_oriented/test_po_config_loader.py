"""Tests für den place-oriented config loader."""
from pathlib import Path
from tempfile import NamedTemporaryFile

from place_oriented.config_loader import Unit, UnitCollection, load_config


def test_unit_parse_line():
    """Test dass Unit einzelne Zeilen korrekt parst."""
    unit = Unit(index=1)
    
    unit.parse_line("AREA 25.5")
    assert unit.area == 25.5
    
    unit.parse_line("MAX_VOLTAGE 400.0")
    assert unit.voltage == 400.0


def test_unit_collection_parse_file():
    """Test dass UnitCollection Datei korrekt parst."""
    config_content = """UNIT 1
AREA 24.2
MAX_VOLTAGE 436.3

UNIT 2
AREA 30.0
MAX_VOLTAGE 500.0"""
    
    with NamedTemporaryFile(mode='w', suffix='.txt', delete=False) as f:
        f.write(config_content)
        f.flush()
        
        collection = UnitCollection(units=[])
        collection.parse_file(Path(f.name))
    
    assert len(collection.units) == 2
    assert collection.sum_area == 54.2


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