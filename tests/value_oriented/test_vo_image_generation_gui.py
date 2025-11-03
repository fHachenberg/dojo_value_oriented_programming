"""
Tests für value-oriented image generation GUI implementation.
"""
import pytest
from value_oriented.image_generation_gui import (
    FormState, 
    DialogState, 
    ImageGenerationDialog
)
from backends.image_generation import ImageStyle, GeneratedImage


def test_form_state_creation():
    """Test dass FormState korrekt erstellt wird."""
    form = FormState()
    assert form.subject == ""
    assert form.avoid_objects == ""
    assert form.image_style == ImageStyle.REALISTIC
    assert form.avoid_styles == ""


def test_form_state_validation():
    """Test FormState Validierung."""
    # Leerer FormState ist ungültig
    form = FormState()
    assert not form.is_valid()
    
    # FormState mit Subject ist gültig
    form = FormState(subject="a cat")
    assert form.is_valid()
    
    # FormState mit nur Whitespace ist ungültig
    form = FormState(subject="   ")
    assert not form.is_valid()


def test_form_state_immutability():
    """Test dass FormState unveränderlich ist.""" 
    form = FormState(subject="original")
    
    # FormState sollte frozen sein
    with pytest.raises(AttributeError):
        form.subject = "modified"


def test_dialog_state_creation():
    """Test dass DialogState korrekt erstellt wird."""
    state = DialogState()
    assert isinstance(state.form, FormState)
    assert state.generated_image is None


def test_dialog_state_update_subject():
    """Test Subject-Update im DialogState."""
    state = DialogState()
    new_state = state.update_subject("a red car")
    
    assert state.form.subject == ""  # Original unverändert
    assert new_state.form.subject == "a red car"


def test_dialog_state_update_avoid_objects():
    """Test Avoid-Objects-Update im DialogState."""
    state = DialogState()
    new_state = state.update_avoid_objects("dogs, cats")
    
    assert state.form.avoid_objects == ""  # Original unverändert
    assert new_state.form.avoid_objects == "dogs, cats"


def test_dialog_state_update_style():
    """Test Style-Update im DialogState."""
    state = DialogState()
    new_state = state.update_style("watercolor")
    
    assert state.form.image_style == ImageStyle.REALISTIC  # Original unverändert
    assert new_state.form.image_style == ImageStyle.WATERCOLOR


def test_dialog_state_update_style_invalid():
    """Test dass ungültiger Style auf Realistic zurückfällt."""
    state = DialogState()
    new_state = state.update_style("invalid_style")
    
    assert new_state.form.image_style == ImageStyle.REALISTIC


def test_dialog_state_update_avoid_styles():
    """Test Avoid-Styles-Update im DialogState."""
    state = DialogState()
    new_state = state.update_avoid_styles("cartoon, anime")
    
    assert state.form.avoid_styles == ""  # Original unverändert
    assert new_state.form.avoid_styles == "cartoon, anime"


def test_dialog_state_generate_image():
    """Test Bildgenerierung im DialogState."""
    state = DialogState()
    state = state.update_subject("a blue car")
    
    new_state = state.generate_image()
    
    assert state.generated_image is None  # Original unverändert
    assert new_state.generated_image is not None
    assert isinstance(new_state.generated_image, GeneratedImage)


def test_dialog_state_generate_image_invalid_form():
    """Test dass ungültiger FormState keine Bildgenerierung auslöst."""
    state = DialogState()  # Leerer Subject
    new_state = state.generate_image()
    
    assert new_state.generated_image is None


def test_dialog_state_clear_all():
    """Test Clear-All im DialogState."""
    state = DialogState()
    state = state.update_subject("test")
    state = state.update_avoid_objects("test")
    
    cleared_state = state.clear_all()
    
    expected = DialogState()
    assert cleared_state == expected


def test_dialog_state_immutability():
    """Test dass DialogState unveränderlich ist."""
    state = DialogState()
    original_id = id(state)
    
    new_state = state.update_subject("test")
    
    # Verschiedene Objekte
    assert id(new_state) != original_id
    assert state.form.subject == ""
    assert new_state.form.subject == "test"


def test_image_generation_dialog_creation():
    """Test dass ImageGenerationDialog korrekt erstellt wird."""
    dialog = ImageGenerationDialog()
    
    state = dialog.get_state()
    assert isinstance(state, DialogState)
    assert state.form.subject == ""
    assert state.form.avoid_objects == ""
    assert state.form.image_style == ImageStyle.REALISTIC
    assert state.form.avoid_styles == ""
    assert state.generated_image is None


def test_image_generation_dialog_with_initial_state():
    """Test Dialog mit initialem Zustand."""
    initial_form = FormState(subject="initial", avoid_objects="test")
    initial_state = DialogState(form=initial_form)
    
    dialog = ImageGenerationDialog(initial_state)
    
    state = dialog.get_state()
    assert state.form.subject == "initial"
    assert state.form.avoid_objects == "test"


def test_image_generation_dialog_on_form_change():
    """Test on_form_change Slot im Dialog."""
    dialog = ImageGenerationDialog()
    
    # on_form_change sollte den aktuellen Zustand beibehalten
    original_state = dialog.get_state()
    dialog.on_form_change()
    new_state = dialog.get_state()
    
    assert original_state == new_state


def test_image_generation_dialog_on_generate_clicked():
    """Test on_generate_clicked Slot im Dialog."""
    # Erstelle Dialog mit gültigem Subject
    initial_form = FormState(subject="a mountain")
    initial_state = DialogState(form=initial_form)
    dialog = ImageGenerationDialog(initial_state)
    
    dialog.on_generate_clicked()
    
    state = dialog.get_state()
    assert state.generated_image is not None
    assert isinstance(state.generated_image, GeneratedImage)


def test_image_generation_dialog_on_generate_clicked_invalid():
    """Test on_generate_clicked mit ungültigem FormState."""
    dialog = ImageGenerationDialog()  # Leerer Subject
    
    dialog.on_generate_clicked()
    
    state = dialog.get_state()
    assert state.generated_image is None


def test_image_generation_dialog_on_clear_all_clicked():
    """Test on_clear_all_clicked Slot im Dialog."""
    # Erstelle Dialog mit Daten
    initial_form = FormState(subject="test", avoid_objects="test objects")
    initial_state = DialogState(form=initial_form)
    dialog = ImageGenerationDialog(initial_state)
    
    dialog.on_clear_all_clicked()
    
    state = dialog.get_state()
    expected_state = DialogState()
    assert state == expected_state


def test_image_generation_dialog_get_set_state():
    """Test Zustand-Serialisierung und -Deserialisierung."""
    # Erstelle Dialog mit Daten
    initial_form = FormState(subject="serialization test", avoid_objects="test objects")
    initial_state = DialogState(form=initial_form)
    dialog = ImageGenerationDialog(initial_state)
    
    # Serialisiere Zustand
    saved_state = dialog.get_state()
    
    # Erstelle neuen Dialog
    new_dialog = ImageGenerationDialog()
    
    # Deserialisiere Zustand
    new_dialog.set_state(saved_state)
    
    new_state = new_dialog.get_state()
    assert new_state.form.subject == "serialization test"
    assert new_state.form.avoid_objects == "test objects"