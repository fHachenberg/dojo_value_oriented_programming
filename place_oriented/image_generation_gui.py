"""
Dies ist ein Mockup für eine GUI zur Bildgenerierung mit einem Prompt.
Sie funktioniert nicht wirklich als GUI, weil der eigentliche Fensterzustand
nicht explizit modelliert wird. Dies müsste im Falle von Qt5 das Dialog-Objekt
sein. Wir wollen hier nur das Prinzip erproben und haben deshalb keine Qt5-
Abhängigkeit eingebaut.

Auch ist das Backend für die Bild-Generierung nur ein Stub.

Aufgaben:

1. Wie würdet ihr diesen Dialog möglichst werteorientiert umbauen? Ihr müsst
   die öffentliche API dieses Dialogs NICHT konstant halten. Versucht ein 
   Refactoring in einer Kopie dieser Datei. 
   Falls ihr keine Idee habt oder euer Ergebnis vergleichen wollt,
   schaut in `value_oriented/image_generation_gui.py` nach.
2. Die Einstellung für `subject` soll nun nur noch möglich sein, wenn der 
   Style nicht auf `ABSTRACT` gesetzt ist. Implementiert dieses Feature in
   beiden Versionen und vergleicht Aufwand und Komplexität.

"""
from dataclasses import dataclass
from typing import Optional

from backends.image_generation import ImageGenerationAPI, ImageStyle, GeneratedImage


@dataclass
class ImageGenerationDialog:
    """
    Platzhalter für das Window-Objekt, z.B. ein Qt5-Dialog.
    """
    
    subject: str = ""
    avoid_objects: str = ""
    image_style: ImageStyle = ImageStyle.REALISTIC
    avoid_styles: str = ""
    generated_image: Optional[GeneratedImage] = None

    def on_set_subject(self, subject: str) -> None:
        """
        Slot für Subject-Eingabefeld.
        """
        self.subject = subject.strip()

    def on_set_avoid_objects(self, objects_text: str) -> None:
        """
        Slot für Avoid-Objects-Eingabefeld.
        """
        self.avoid_objects = objects_text.strip()

    def on_set_image_style(self, style_name: str) -> None:
        """
        Slot für Style-Auswahl.
        """
        try:
            self.image_style = ImageStyle(style_name.lower())
        except ValueError:
            self.image_style = ImageStyle.REALISTIC

    def on_set_avoid_styles(self, styles_text: str) -> None:
        """
        Slot für Avoid-Styles-Eingabefeld.
        """
        self.avoid_styles = styles_text.strip()

    def on_generate_clicked(self) -> None:
        """
        Slot für Generate-Button.
        """
        if not self.subject:
            return
        
        # Erstelle Prompt aus aktuellem Zustand
        prompt_parts = [f"Generate image of {self.subject}"]
        
        if self.avoid_objects:
            prompt_parts.append(f"avoid: {self.avoid_objects}")
        
        if self.avoid_styles:
            prompt_parts.append(f"avoid style: {self.avoid_styles}")
        
        prompt = " | ".join(prompt_parts)
        
        # Generiere Bild über Backend
        self.generated_image = ImageGenerationAPI.generate_image_from_prompt(
            prompt=prompt,
            style=self.image_style
        )

    def on_clear_all_clicked(self) -> None:
        """
        Slot für Clear-Button.
        """
        self.subject = ""
        self.avoid_objects = ""
        self.image_style = ImageStyle.REALISTIC
        self.avoid_styles = ""
        self.generated_image = None