"""
Tests für place-oriented image generation GUI implementation.
"""
import pytest
from place_oriented.image_generation_gui import ImageGenerationDialog
from backends.image_generation import ImageStyle, GeneratedImage


def test_image_generation_dialog_creation():
    """Test dass ImageGenerationDialog korrekt erstellt wird."""
    dialog = ImageGenerationDialog()
    
    assert dialog.subject == ""
    assert dialog.avoid_objects == ""
    assert dialog.image_style == ImageStyle.REALISTIC
    assert dialog.avoid_styles == ""
    assert dialog.generated_image is None


def test_image_generation_dialog_with_custom_values():
    """Test Dialog mit benutzerdefinierten Werten."""
    dialog = ImageGenerationDialog(
        subject="a mountain",
        avoid_objects="people, cars",
        image_style=ImageStyle.WATERCOLOR,
        avoid_styles="cartoon",
        generated_image=None
    )
    
    assert dialog.subject == "a mountain"
    assert dialog.avoid_objects == "people, cars"
    assert dialog.image_style == ImageStyle.WATERCOLOR
    assert dialog.avoid_styles == "cartoon"
    assert dialog.generated_image is None


def test_on_set_subject():
    """Test on_set_subject Slot."""
    dialog = ImageGenerationDialog()
    
    dialog.on_set_subject("a red car")
    assert dialog.subject == "a red car"
    
    # Test Whitespace-Entfernung
    dialog.on_set_subject("  a blue house  ")
    assert dialog.subject == "a blue house"


def test_on_set_avoid_objects():
    """Test on_set_avoid_objects Slot."""
    dialog = ImageGenerationDialog()
    
    dialog.on_set_avoid_objects("dogs, cats")
    assert dialog.avoid_objects == "dogs, cats"
    
    # Test Whitespace-Entfernung
    dialog.on_set_avoid_objects("  people, cars  ")
    assert dialog.avoid_objects == "people, cars"


def test_on_set_image_style():
    """Test on_set_image_style Slot."""
    dialog = ImageGenerationDialog()
    
    # Gültiger Style
    dialog.on_set_image_style("watercolor")
    assert dialog.image_style == ImageStyle.WATERCOLOR
    
    # Großschreibung sollte funktionieren
    dialog.on_set_image_style("CARTOON")
    assert dialog.image_style == ImageStyle.CARTOON
    
    # Gemischte Schreibung
    dialog.on_set_image_style("Abstract")
    assert dialog.image_style == ImageStyle.ABSTRACT


def test_on_set_image_style_invalid():
    """Test on_set_image_style mit ungültigem Style."""
    dialog = ImageGenerationDialog()
    original_style = dialog.image_style
    
    # Ungültiger Style sollte auf REALISTIC zurückfallen
    dialog.on_set_image_style("invalid_style")
    assert dialog.image_style == ImageStyle.REALISTIC
    
    # Setze einen anderen Style und teste ungültigen Wert
    dialog.image_style = ImageStyle.WATERCOLOR
    dialog.on_set_image_style("nonexistent")
    assert dialog.image_style == ImageStyle.REALISTIC


def test_on_set_avoid_styles():
    """Test on_set_avoid_styles Slot."""
    dialog = ImageGenerationDialog()
    
    dialog.on_set_avoid_styles("cartoon, 3d")
    assert dialog.avoid_styles == "cartoon, 3d"
    
    # Test Whitespace-Entfernung
    dialog.on_set_avoid_styles("  anime, manga  ")
    assert dialog.avoid_styles == "anime, manga"


def test_on_generate_clicked():
    """Test on_generate_clicked Slot."""
    dialog = ImageGenerationDialog()
    dialog.subject = "a mountain landscape"
    
    dialog.on_generate_clicked()
    
    assert dialog.generated_image is not None
    assert isinstance(dialog.generated_image, GeneratedImage)
    assert dialog.generated_image.prompt.startswith("Generate image of a mountain landscape")


def test_on_generate_clicked_empty_subject():
    """Test on_generate_clicked mit leerem Subject."""
    dialog = ImageGenerationDialog()
    # subject bleibt leer
    
    dialog.on_generate_clicked()
    
    # Sollte keine Bildgenerierung auslösen
    assert dialog.generated_image is None


def test_on_generate_clicked_with_avoid_objects():
    """Test on_generate_clicked mit Avoid-Objects."""
    dialog = ImageGenerationDialog()
    dialog.subject = "a forest"
    dialog.avoid_objects = "people, cars"
    
    dialog.on_generate_clicked()
    
    assert dialog.generated_image is not None
    expected_prompt = "Generate image of a forest | avoid: people, cars"
    assert dialog.generated_image.prompt == expected_prompt


def test_on_generate_clicked_with_avoid_styles():
    """Test on_generate_clicked mit Avoid-Styles."""
    dialog = ImageGenerationDialog()
    dialog.subject = "a castle"
    dialog.avoid_styles = "cartoon, anime"
    
    dialog.on_generate_clicked()
    
    assert dialog.generated_image is not None
    expected_prompt = "Generate image of a castle | avoid style: cartoon, anime"
    assert dialog.generated_image.prompt == expected_prompt


def test_on_generate_clicked_with_all_options():
    """Test on_generate_clicked mit allen Optionen."""
    dialog = ImageGenerationDialog()
    dialog.subject = "a sunset"
    dialog.avoid_objects = "buildings"
    dialog.avoid_styles = "abstract"
    dialog.image_style = ImageStyle.WATERCOLOR
    
    dialog.on_generate_clicked()
    
    assert dialog.generated_image is not None
    expected_prompt = "Generate image of a sunset | avoid: buildings | avoid style: abstract"
    assert dialog.generated_image.prompt == expected_prompt
    assert dialog.generated_image.style == ImageStyle.WATERCOLOR


def test_on_clear_all_clicked():
    """Test on_clear_all_clicked Slot."""
    dialog = ImageGenerationDialog()
    
    # Setze alle Felder
    dialog.subject = "test subject"
    dialog.avoid_objects = "test objects"
    dialog.image_style = ImageStyle.CARTOON
    dialog.avoid_styles = "test styles"
    dialog.generated_image = GeneratedImage(
        prompt="test", 
        style=ImageStyle.REALISTIC, 
        width=512, 
        height=512, 
        image_data="test_data"
    )
    
    dialog.on_clear_all_clicked()
    
    # Alle Felder sollten zurückgesetzt sein
    assert dialog.subject == ""
    assert dialog.avoid_objects == ""
    assert dialog.image_style == ImageStyle.REALISTIC
    assert dialog.avoid_styles == ""
    assert dialog.generated_image is None


def test_dialog_mutability():
    """Test dass Dialog veränderbar ist (place-oriented)."""
    dialog = ImageGenerationDialog()
    
    # Direkter Zugriff sollte möglich sein
    dialog.subject = "direct assignment"
    assert dialog.subject == "direct assignment"
    
    # Felder können direkt verändert werden
    dialog.image_style = ImageStyle.ABSTRACT
    assert dialog.image_style == ImageStyle.ABSTRACT


def test_state_persistence_between_operations():
    """Test dass Zustand zwischen Operationen erhalten bleibt."""
    dialog = ImageGenerationDialog()
    
    # Setze Zustand über Slots
    dialog.on_set_subject("persistent test")
    dialog.on_set_avoid_objects("persistent objects")
    dialog.on_set_image_style("watercolor")
    
    # Generiere Bild
    dialog.on_generate_clicked()
    
    # Zustand sollte weiterhin da sein
    assert dialog.subject == "persistent test"
    assert dialog.avoid_objects == "persistent objects"
    assert dialog.image_style == ImageStyle.WATERCOLOR
    assert dialog.generated_image is not None


def test_multiple_generate_operations():
    """Test mehrfache Bildgenerierung überschreibt vorherige."""
    dialog = ImageGenerationDialog()
    dialog.subject = "first image"
    
    # Erste Generierung
    dialog.on_generate_clicked()
    first_image = dialog.generated_image
    
    # Ändere Subject
    dialog.subject = "second image"
    
    # Zweite Generierung
    dialog.on_generate_clicked()
    second_image = dialog.generated_image
    
    # Sollten unterschiedliche Bilder sein
    assert first_image is not second_image
    assert first_image.prompt != second_image.prompt


def test_slot_method_chaining():
    """Test dass Slot-Methoden in Folge aufgerufen werden können."""
    dialog = ImageGenerationDialog()
    
    # Mehrere Slots hintereinander
    dialog.on_set_subject("chaining test")
    dialog.on_set_avoid_objects("test objects")
    dialog.on_set_image_style("cartoon")
    dialog.on_set_avoid_styles("test styles")
    
    # Alle Werte sollten gesetzt sein
    assert dialog.subject == "chaining test"
    assert dialog.avoid_objects == "test objects"
    assert dialog.image_style == ImageStyle.CARTOON
    assert dialog.avoid_styles == "test styles"
    
    # Generate sollte funktionieren
    dialog.on_generate_clicked()
    assert dialog.generated_image is not None


def test_empty_string_handling():
    """Test Behandlung von leeren Strings."""
    dialog = ImageGenerationDialog()
    
    # Leere Strings setzen
    dialog.on_set_subject("")
    dialog.on_set_avoid_objects("")
    dialog.on_set_avoid_styles("")
    
    assert dialog.subject == ""
    assert dialog.avoid_objects == ""
    assert dialog.avoid_styles == ""
    
    # Generate sollte nicht funktionieren bei leerem Subject
    dialog.on_generate_clicked()
    assert dialog.generated_image is None