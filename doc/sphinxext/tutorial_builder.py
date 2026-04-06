from pathlib import Path
import warnings

from jinja2 import Environment
import yaml

import numpy as np
import matplotlib as mpl
import seaborn as sns
import seaborn.objects as so


TEMPLATE = """
:notoc:

.. _tutorial:

User guide and tutorial
=======================
{% for section in sections %}
{{ section.header }}
{% for page in section.pages %}
.. grid:: 1
  :gutter: 2

  .. grid-item-card::

    .. grid:: 2

      .. grid-item::
        :columns: 3

        .. image:: ./tutorial/{{ page }}.svg
          :target: ./tutorial/{{ page }}.html

      .. grid-item::
        :columns: 9
        :margin: auto

        .. toctree::
          :maxdepth: 2

          tutorial/{{ page }}
{% endfor %}
{% endfor %}
"""


def main(app):

    pass


def write_thumbnail(svg_path, page):

    pass


def introduction():

    pass


def function_overview():

    pass


def data_structure():

    pass


def error_bars():

    pass


def properties():

    pass


def objects_interface():

    pass


def relational():

    pass


def distributions():

    pass


def categorical():

    pass


def regression():

    pass


def axis_grids():

    pass


def aesthetics():

    pass


def color_palettes():

    pass


def setup(app):
    pass
