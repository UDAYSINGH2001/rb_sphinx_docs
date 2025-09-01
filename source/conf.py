import os
import sys
sys.path.insert(0, os.path.abspath('.'))

project = 'Linux Internals & RuggedBoard Embedded Linux Applications'
author = 'Uday Singh'
release = '1.0'

extensions = [
    'sphinx.ext.autodoc',
    'sphinx.ext.napoleon',
    'sphinx.ext.todo',
    'sphinx.ext.viewcode',
]

templates_path = ['_templates']
exclude_patterns = []

# HTML
html_theme = 'sphinx_rtd_theme'
html_static_path = ['_static']

# Options for HTML output
html_theme_options = {
    'collapse_navigation': False,
    'navigation_depth': 4,
    'sticky_navigation': True,
    'style_external_links': True,
}

# Internationalization
language = 'en'

# Enable TODOs
todo_include_todos = True
