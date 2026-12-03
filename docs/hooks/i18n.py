"""
Glue between the `i18n` plugin and the other documentation plugins.

1. `gen-files` writes the code reference pages to a temporary directory,
   but `i18n` only keeps files located inside `docs_dir` and drops the rest.
   We hide the generated pages from `i18n` and add them back right after it,
   so the code reference is built (in English) for every language.

2. `i18n` builds each extra language with a nested build that reuses the same
   plugin instances, so `autorefs` still remembers the anchors of the previous
   language and reports them as duplicates. We reset it before every build.
"""

from mkdocs.config.defaults import MkDocsConfig
from mkdocs.structure.files import Files


def _wrap_i18n_on_files(i18n_on_files, gen_files):
    def on_files(files: Files, config: MkDocsConfig, **kwargs):
        gen_dir = gen_files._dir.name
        generated = [f for f in files if f.abs_src_path and f.abs_src_path.startswith(gen_dir)]
        for file in generated:
            files.remove(file)

        files = i18n_on_files(files, config=config, **kwargs)

        for file in generated:
            if files.get_file_from_path(file.src_uri) is None:
                files.append(file)
        return files

    on_files.wrapped_by_meringue = True
    return on_files


def on_config(config: MkDocsConfig):
    i18n = config.plugins.get("i18n")
    gen_files = config.plugins.get("gen-files")
    if i18n is None or gen_files is None:
        return

    events = config.plugins.events["files"]
    for index, method in enumerate(events):
        if getattr(method, "__self__", None) is i18n:
            events[index] = _wrap_i18n_on_files(method, gen_files)


def on_pre_build(config: MkDocsConfig):
    autorefs = config.plugins.get("autorefs")
    if autorefs is None:
        return

    for name in (
        "_primary_url_map",
        "_secondary_url_map",
        "_title_map",
        "_breadcrumbs_map",
        "_abs_url_map",
    ):
        if isinstance(getattr(autorefs, name, None), dict):
            getattr(autorefs, name).clear()
