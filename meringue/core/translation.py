from django.apps import apps

from modeltranslation.translator import TranslationOptions
from modeltranslation.translator import translator


def _has_translate_fields(model):
    return bool(getattr(model._meta, "m_translate_fields", None))


# Parents must be registered before their children, otherwise modeltranslation fails.
models = sorted(apps.get_models(), key=lambda model: len(model._meta.get_parent_list()))

for model in models:
    if model in translator.get_registered_models():
        continue

    fields = getattr(model._meta, "m_translate_fields", None) or ()

    # Meta is not inherited, so children of translated models (multi-table, polymorphic)
    # are registered too, even without fields of their own.
    if not fields and not any(_has_translate_fields(p) for p in model._meta.get_parent_list()):
        continue

    translator.register(
        model,
        type(
            str(model.__name__ + "Translation"),
            (TranslationOptions,),
            {"fields": fields},
        ),
    )
