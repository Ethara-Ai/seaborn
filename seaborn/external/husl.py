import operator
import math

__version__ = "2.1.0"


m = [
    [3.2406, -1.5372, -0.4986],
    [-0.9689, 1.8758, 0.0415],
    [0.0557, -0.2040, 1.0570]
]

m_inv = [
    [0.4124, 0.3576, 0.1805],
    [0.2126, 0.7152, 0.0722],
    [0.0193, 0.1192, 0.9505]
]

# Hard-coded D65 illuminant
refX = 0.95047
refY = 1.00000
refZ = 1.08883
refU = 0.19784
refV = 0.46834
lab_e = 0.008856
lab_k = 903.3


# Public API

def husl_to_rgb(h, s, l):
    pass


def husl_to_hex(h, s, l):
    pass


def rgb_to_husl(r, g, b):
    pass


def hex_to_husl(hex):
    pass


def huslp_to_rgb(h, s, l):
    pass


def huslp_to_hex(h, s, l):
    pass


def rgb_to_huslp(r, g, b):
    pass


def hex_to_huslp(hex):
    pass


def lch_to_rgb(l, c, h):
    pass


def rgb_to_lch(r, g, b):
    pass


def max_chroma(L, H):
    pass


def _hrad_extremum(L):
    pass


def max_chroma_pastel(L):
    pass


def dot_product(a, b):
    pass


def f(t):
    pass


def f_inv(t):
    pass


def from_linear(c):
    pass


def to_linear(c):
    pass


def rgb_prepare(triple):
    pass


def hex_to_rgb(hex):
    pass


def rgb_to_hex(triple):
    pass


def xyz_to_rgb(triple):
    pass


def rgb_to_xyz(triple):
    pass


def xyz_to_luv(triple):
    pass


def luv_to_xyz(triple):
    pass


def luv_to_lch(triple):
    pass


def lch_to_luv(triple):
    pass


def husl_to_lch(triple):
    pass


def lch_to_husl(triple):
    pass


def huslp_to_lch(triple):
    pass


def lch_to_huslp(triple):
    pass
