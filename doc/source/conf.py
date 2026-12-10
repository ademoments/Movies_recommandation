"""Configuration Sphinx pour la documentation de movie_rec."""

project = "movie-rec"
copyright = "2026"
author = "Djibril Dahoub"
release = "0.1.0"

extensions = [
    "sphinx.ext.autodoc",
    "sphinx.ext.napoleon",
    "sphinx.ext.mathjax",
]

napoleon_google_docstring = True

html_theme = "alabaster"