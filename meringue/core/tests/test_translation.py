from test_project.models import TranslatedChildModel
from test_project.models import TranslatedModel


def test_translate_fields():
    """
    Checking the registration of fields for translation
    """

    instance = TranslatedModel()
    assert hasattr(instance, "name")
    assert hasattr(instance, "name_ru")
    assert hasattr(instance, "name_en")


def test_translate_fields_inherited():
    """
    Checking the registration of parent fields for translation in a child model
    """

    instance = TranslatedChildModel()
    assert hasattr(instance, "name_ru")
    assert hasattr(instance, "name_en")
