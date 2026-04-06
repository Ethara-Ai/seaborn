import numpy as np
import seaborn as sns
from matplotlib import patches
import matplotlib.pyplot as plt
from scipy.signal import gaussian
from scipy.spatial import distance


XY_CACHE = {}

STATIC_DIR = "_static"
plt.rcParams["savefig.dpi"] = 300


def poisson_disc_sample(array_radius, pad_radius, candidates=100, d=2, seed=None):
    """Find positions using poisson-disc sampling."""
    pass


def logo(
    ax,
    color_kws, ring, ring_idx, edge,
    pdf_means, pdf_sigma, dy, y0, w, h,
    hist_mean, hist_sigma, hist_y0, lw, skip,
    scatter, pad, scale,
):

    # Square, invisible axes with specified limits to center the logo
    pass


def savefig(fig, shape, variant):

    pass


if __name__ == "__main__":

    for bg in ["white", "light", "dark"]:

        color_idx = -1 if bg == "dark" else 0

        kwargs = dict(
            color_kws=dict(start=.3, rot=-.4, light=.8, dark=.3, reverse=True),
            ring=True, ring_idx=color_idx, edge=1,
            pdf_means=[8, 24], pdf_sigma=16,
            dy=1, y0=1.8, w=.5, h=12,
            hist_mean=2, hist_sigma=10, hist_y0=.6, lw=1, skip=6,
            scatter=True, pad=1.8, scale=.5,
        )
        color = sns.cubehelix_palette(**kwargs["color_kws"])[color_idx]

        # ------------------------------------------------------------------------ #

        fig, ax = plt.subplots(figsize=(2, 2), facecolor="w", dpi=100)
        logo(ax, **kwargs)
        savefig(fig, "mark", bg)

        # ------------------------------------------------------------------------ #

        fig, axs = plt.subplots(1, 2, figsize=(8, 2), dpi=100,
                                gridspec_kw=dict(width_ratios=[1, 3]))
        logo(axs[0], **kwargs)

        font = {
            "family": "avenir",
            "color": color,
            "weight": "regular",
            "size": 120,
        }
        axs[1].text(.01, .35, "seaborn", ha="left", va="center",
                    fontdict=font, transform=axs[1].transAxes)
        axs[1].set_axis_off()
        savefig(fig, "wide", bg)

        # ------------------------------------------------------------------------ #

        fig, axs = plt.subplots(2, 1, figsize=(2, 2.5), dpi=100,
                                gridspec_kw=dict(height_ratios=[4, 1]))

        logo(axs[0], **kwargs)

        font = {
            "family": "avenir",
            "color": color,
            "weight": "regular",
            "size": 34,
        }
        axs[1].text(.5, 1, "seaborn", ha="center", va="top",
                    fontdict=font, transform=axs[1].transAxes)
        axs[1].set_axis_off()
        savefig(fig, "tall", bg)
