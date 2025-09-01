# Linux Internals & RuggedBoard Sphinx Docs

This repo contains a Sphinx documentation project for your course outline.

## Quick Start (Ubuntu)

1) Install system dependencies (recommended):
```bash
sudo apt update
sudo apt install -y python3-venv python3-pip
```

2) Create & activate a virtual environment:
```bash
python3 -m venv .venv
source .venv/bin/activate
```

3) Install Python packages:
```bash
pip install -r requirements.txt
```

4) Build the docs:
```bash
make html
```

5) Open in browser:
```bash
xdg-open build/html/index.html
```

## Add New Pages

- Create a new `.rst` file under `source/`.
- Add it to the `toctree` in `source/index.rst`.

## Tips for Attractive UI ("GUI look")

- The project uses `sphinx_rtd_theme`. For a different look, try:
  - `pip install furo` and set `html_theme = 'furo'` in `conf.py`
  - or `pip install pydata-sphinx-theme` and set `html_theme = 'pydata_sphinx_theme'`

- Use admonitions and notes in your `.rst`:
```
.. note::
   This is an important tip.

.. warning::
   Be careful with root commands.
```

- Use code blocks:
```
.. code-block:: bash

   sudo apt update && sudo apt upgrade -y
```

- Use tables of contents in each section page with a local `toctree`.