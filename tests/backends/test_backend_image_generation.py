"""Tests für image_generation backend."""
import pytest
from backends.image_generation import (
    ImageStyle,
    GeneratedImage, 
    ImageGenerationAPI
)


def test_image_style_enum():
    """Test dass ImageStyle Enum korrekt funktioniert."""
    assert ImageStyle.REALISTIC.value == "realistic"
    assert ImageStyle.CARTOON.value == "cartoon"
    assert ImageStyle.ABSTRACT.value == "abstract"
    assert ImageStyle.WATERCOLOR.value == "watercolor"
    
    # Alle Stile sollten verfügbar sein
    all_styles = list(ImageStyle)
    assert len(all_styles) == 4


def test_generated_image_immutability():
    """Test dass GeneratedImage unveränderlich ist."""
    image = GeneratedImage(
        prompt="test prompt",
        style=ImageStyle.REALISTIC,
        width=256,
        height=256
    )
    
    expected = GeneratedImage(
        prompt="test prompt",
        style=ImageStyle.REALISTIC, 
        width=256,
        height=256,
        image_data="simulated_image_data"
    )
    assert image == expected
    
    # Sollte frozen sein
    with pytest.raises(AttributeError):
        image.prompt = "new prompt"


def test_generated_image_defaults():
    """Test dass GeneratedImage Default-Werte korrekt setzt."""
    image = GeneratedImage(
        prompt="test",
        style=ImageStyle.CARTOON
    )
    
    # Default-Werte
    expected = GeneratedImage(
        prompt="test",
        style=ImageStyle.CARTOON,
        width=512,
        height=512,
        image_data="simulated_image_data"
    )
    assert image == expected


def test_image_generation_api_basic():
    """Test grundlegende Bildgenerierung."""
    image = ImageGenerationAPI.generate_image_from_prompt("a red car")
    
    assert isinstance(image, GeneratedImage)
    assert image.prompt == "a red car"
    assert image.style == ImageStyle.REALISTIC  # Default
    assert image.width == 512
    assert image.height == 512
    assert len(image.image_data) > 0


def test_image_generation_api_with_parameters():
    """Test Bildgenerierung mit allen Parametern."""
    image = ImageGenerationAPI.generate_image_from_prompt(
        prompt="blue sky",
        style=ImageStyle.WATERCOLOR,
        width=1024,
        height=768
    )
    
    assert image.prompt == "blue sky"
    assert image.style == ImageStyle.WATERCOLOR
    assert image.width == 1024
    assert image.height == 768


def test_image_generation_deterministic():
    """Test dass Bildgenerierung deterministisch ist."""
    image1 = ImageGenerationAPI.generate_image_from_prompt("same prompt")
    image2 = ImageGenerationAPI.generate_image_from_prompt("same prompt")
    
    # Sollte identische Ergebnisse liefern
    assert image1.image_data == image2.image_data
    assert image1.prompt == image2.prompt
    assert image1.style == image2.style


def test_image_generation_different_prompts():
    """Test dass verschiedene Prompts verschiedene Bilder ergeben."""
    image1 = ImageGenerationAPI.generate_image_from_prompt("cat")
    image2 = ImageGenerationAPI.generate_image_from_prompt("dog")
    
    # Verschiedene Prompts sollten verschiedene image_data haben
    assert image1.image_data != image2.image_data
    assert image1.prompt != image2.prompt


def test_image_generation_different_styles():
    """Test dass verschiedene Stile verschiedene Bilder ergeben."""
    image1 = ImageGenerationAPI.generate_image_from_prompt("tree", ImageStyle.REALISTIC)
    image2 = ImageGenerationAPI.generate_image_from_prompt("tree", ImageStyle.CARTOON)
    
    # Gleicher Prompt, verschiedene Stile
    assert image1.prompt == image2.prompt
    assert image1.style != image2.style
    assert image1.image_data != image2.image_data


def test_validate_prompt():
    """Test der Prompt-Validierung."""
    # Gültige Prompts
    assert ImageGenerationAPI.validate_prompt("valid prompt")
    assert ImageGenerationAPI.validate_prompt("short")
    assert ImageGenerationAPI.validate_prompt("  valid with spaces  ")
    
    # Ungültige Prompts
    assert not ImageGenerationAPI.validate_prompt("")
    assert not ImageGenerationAPI.validate_prompt("   ")
    assert not ImageGenerationAPI.validate_prompt("\t\n")


def test_image_generation_with_dimensions():
    """Test verschiedene Bildgrößen."""
    sizes = [(256, 256), (512, 512), (1024, 768), (800, 600)]
    
    for width, height in sizes:
        image = ImageGenerationAPI.generate_image_from_prompt(
            "test image",
            width=width,
            height=height
        )
        
        assert image.width == width
        assert image.height == height


def test_image_data_format():
    """Test dass image_data im erwarteten Format ist."""
    image = ImageGenerationAPI.generate_image_from_prompt("format test")
    
    # Sollte fake filename format haben
    assert image.image_data.startswith("fake_image_data_")
    assert image.image_data.endswith(".jpg")
    
    # Sollte numerisch ID enthalten
    parts = image.image_data.split("_")
    assert len(parts) >= 4  # fake_image_data_XXXX.jpg