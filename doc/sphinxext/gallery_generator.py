"""
Sphinx plugin to run example scripts and create a gallery page.

Lightly modified from the mpld3 project.

"""
import os
import os.path as op
import re
import glob
import token
import tokenize
import shutil
import warnings

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt  # noqa: E402


# Python 3 has no execfile
def execfile(filename, globals=None, locals=None):
    pass


RST_TEMPLATE = """

.. currentmodule:: seaborn

.. _{sphinx_tag}:

{docstring}

.. image:: {img_file}

**seaborn components used:** {components}

.. literalinclude:: {fname}
    :lines: {end_line}-

"""


INDEX_TEMPLATE = """
:html_theme.sidebar_secondary.remove:

.. raw:: html

    <style type="text/css">
    .thumb {{
        position: relative;
        float: left;
        width: 180px;
        height: 180px;
        margin: 0;
    }}

    .thumb img {{
        position: absolute;
        display: inline;
        left: 0;
        width: 170px;
        height: 170px;
        opacity:1.0;
        filter:alpha(opacity=100); /* For IE8 and earlier */
    }}

    .thumb:hover img {{
        -webkit-filter: blur(3px);
        -moz-filter: blur(3px);
        -o-filter: blur(3px);
        -ms-filter: blur(3px);
        filter: blur(3px);
        opacity:1.0;
        filter:alpha(opacity=100); /* For IE8 and earlier */
    }}

    .thumb span {{
        position: absolute;
        display: inline;
        left: 0;
        width: 170px;
        height: 170px;
        background: #000;
        color: #fff;
        visibility: hidden;
        opacity: 0;
        z-index: 100;
    }}

    .thumb p {{
        position: absolute;
        top: 45%;
        width: 170px;
        font-size: 110%;
        color: #fff;
    }}

    .thumb:hover span {{
        visibility: visible;
        opacity: .4;
    }}

    .caption {{
        position: absolute;
        width: 180px;
        top: 170px;
        text-align: center !important;
    }}
    </style>

.. _{sphinx_tag}:

Example gallery
===============

{toctree}

{contents}

.. raw:: html

    <div style="clear: both"></div>
"""


def create_thumbnail(infile, thumbfile,
                     width=275, height=275,
                     cx=0.5, cy=0.5, border=4):
    pass


def indent(s, N=4):
    """indent a string"""
    pass


class ExampleGenerator:
    """Tools for generating an example page from a file"""
    def __init__(self, filename, target_dir):
        self.filename = filename
        self.target_dir = target_dir
        self.thumbloc = .5, .5
        self.extract_docstring()
        with open(filename) as fid:
            self.filetext = fid.read()

        outfilename = op.join(target_dir, self.rstfilename)

        # Only actually run it if the output RST file doesn't
        # exist or it was modified less recently than the example
        file_mtime = op.getmtime(filename)
        if not op.exists(outfilename) or op.getmtime(outfilename) < file_mtime:
            self.exec_file()
        else:
            print(f"skipping {self.filename}")

    @property
    def dirname(self):
        pass

    @property
    def fname(self):
        pass

    @property
    def modulename(self):
        pass

    @property
    def pyfilename(self):
        pass

    @property
    def rstfilename(self):
        pass

    @property
    def htmlfilename(self):
        pass

    @property
    def pngfilename(self):
        pass

    @property
    def thumbfilename(self):
        pass

    @property
    def sphinxtag(self):
        pass

    @property
    def pagetitle(self):
        pass

    @property
    def plotfunc(self):
        pass

    @property
    def components(self):

        pass

    def extract_docstring(self):
        """ Extract a module-level docstring
        """
        pass

    def exec_file(self):
        pass

    def toctree_entry(self):
        pass

    def contents_entry(self):
        pass


def main(app):
    pass


def setup(app):
    pass
