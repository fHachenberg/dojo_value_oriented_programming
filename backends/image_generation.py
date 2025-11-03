"""
Fake image generation backend for testing purposes.
Always returns the same deterministic result for testing.
"""
from dataclasses import dataclass
from enum import Enum
from typing import Optional


class ImageStyle(Enum):
    """Verfügbare Bildstile."""
    REALISTIC = "realistic"
    CARTOON = "cartoon"
    ABSTRACT = "abstract"
    WATERCOLOR = "watercolor"


@dataclass(frozen=True)
class GeneratedImage:
    """Unveränderliches generiertes Bild."""
    
    prompt: str
    style: ImageStyle
    width: int = 512
    height: int = 512
    image_data: str = "simulated_image_data"


class ImageGenerationAPI:
    """
    Fake image generation API that always returns deterministic results.
    Simuliert eine Bildgenerierungs-API für Testing-Zwecke.
    """
    
    @staticmethod
    def generate_image_from_prompt(prompt: str, style: ImageStyle = ImageStyle.REALISTIC,
                                 width: int = 512, height: int = 512) -> GeneratedImage:
        """
        Generiert ein fake Bild basierend auf Prompt und Parametern.
        Gibt immer dasselbe deterministische Ergebnis für Tests zurück.
        """
        # Deterministic fake image data based on inputs
        image_id = hash((prompt, style.value, width, height)) % 10000
        
        return GeneratedImage(
            prompt=prompt,
            style=style,
            width=width,
            height=height,
            image_data=f"fake_image_data_{image_id}.jpg"
        )
    
    @staticmethod
    def validate_prompt(prompt: str) -> bool:
        """
        Validiert ob ein Prompt gültig ist.
        Fake validation - gibt False nur für leere Prompts zurück.
        """
        return bool(prompt.strip())