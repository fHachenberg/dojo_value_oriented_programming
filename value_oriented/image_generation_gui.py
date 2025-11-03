"""
Value-oriented implementation of an image generation GUI.
Diese Implementierung nutzt unveränderliche Form-Zustandstypen.
"""
from dataclasses import dataclass, field, replace
from typing import Optional

from backends.image_generation import ImageGenerationAPI, ImageStyle, GeneratedImage


@dataclass(frozen=True)
class FormState:
    """
    Unveränderlicher Zustand des gesamten Formulars.
    Alle Eingabefelder als eine Datenstruktur.
    """
    
    subject: str = ""
    avoid_objects: str = ""
    image_style: ImageStyle = ImageStyle.REALISTIC
    avoid_styles: str = ""

    def is_valid(self) -> bool:
        """
        Prüft ob FormState gültig für Bildgenerierung ist.
        Value-oriented: Reine Validierungsfunktion.
        """
        return bool(self.subject.strip())


@dataclass(frozen=True)
class DialogState:
    """
    Unveränderlicher Zustand des kompletten Dialogs.
    Kombiniert Formular-Zustand mit generiertem Bild.
    """
    
    form: FormState = field(default_factory=FormState)
    generated_image: Optional[GeneratedImage] = None

    def update_subject(self, subject: str) -> 'DialogState':
        """Value-oriented: Erstellt neuen Zustand mit aktualisiertem Subject."""
        new_form = replace(self.form, subject=subject.strip())
        return replace(self, form=new_form)

    def update_avoid_objects(self, objects_text: str) -> 'DialogState':
        """Value-oriented: Erstellt neuen Zustand mit aktualisierten Avoid-Objects."""
        new_form = replace(self.form, avoid_objects=objects_text.strip())
        return replace(self, form=new_form)

    def update_style(self, style_name: str) -> 'DialogState':
        """Value-oriented: Erstellt neuen Zustand mit aktualisiertem Stil."""
        try:
            style = ImageStyle(style_name.lower())
        except ValueError:
            style = ImageStyle.REALISTIC
        
        new_form = replace(self.form, image_style=style)
        return replace(self, form=new_form)

    def update_avoid_styles(self, styles_text: str) -> 'DialogState':
        """Value-oriented: Erstellt neuen Zustand mit aktualisierten Avoid-Styles."""
        new_form = replace(self.form, avoid_styles=styles_text.strip())
        return replace(self, form=new_form)

    def generate_image(self) -> 'DialogState':
        """
        Value-oriented: Erstellt neuen Zustand mit generiertem Bild.
        """
        if not self.form.is_valid():
            return self
        
        # Erstelle Prompt aus Form-Zustand
        prompt_parts = [f"Generate image of {self.form.subject}"]
        
        if self.form.avoid_objects:
            prompt_parts.append(f"avoid: {self.form.avoid_objects}")
        
        if self.form.avoid_styles:
            prompt_parts.append(f"avoid style: {self.form.avoid_styles}")
        
        prompt = " | ".join(prompt_parts)
        
        # Generiere Bild über Backend
        image = ImageGenerationAPI.generate_image_from_prompt(
            prompt=prompt,
            style=self.form.image_style
        )
        
        return replace(self, generated_image=image)

    def clear_all(self) -> 'DialogState':
        """Value-oriented: Erstellt neuen leeren Zustand."""
        return DialogState()


class ImageGenerationDialog:
    """
    Platzhalter für das Window-Objekt, z.B. ein Qt5-Dialog.
    """
    
    def __init__(self, initial_state: Optional[DialogState] = None):
        """Initialisiert Dialog mit gegebenem oder leerem Zustand."""
        self._state = initial_state or DialogState()
    
    def get_state(self) -> DialogState:
        """
        Serialisiert aktuellen Dialog-Zustand.
        Value-oriented: Gibt unveränderlichen Zustand zurück.
        """
        return self._state
    
    def set_state(self, new_state: DialogState) -> None:
        """
        Deserialisiert Dialog-Zustand in Window-Objekt.
        Value-oriented: Setzt kompletten Zustand auf einmal.
        """
        self._state = new_state
    
    def on_form_change(self) -> None:
        """
        Slot für Formular-Änderungen.
        Value-oriented: Aktualisiert Zustand über unveränderliche Operation.
        """
        state = self.get_state()
        self.set_state(state)

    def on_generate_clicked(self) -> None:
        """
        Slot für Generate-Button.
        Value-oriented: Aktualisiert Zustand über unveränderliche Operation.
        """
        self._state = self._state.generate_image()

    def on_clear_all_clicked(self) -> None:
        """
        Slot für Clear-Button.
        Value-oriented: Aktualisiert Zustand über unveränderliche Operation.
        """
        self._state = self._state.clear_all()
    