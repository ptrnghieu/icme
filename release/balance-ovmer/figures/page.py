"""A page measured in points, for figures with hand-placed text (Figures 1, 2, 7 and 8)."""

from matplotlib.font_manager import FontProperties
from matplotlib.textpath import TextPath

from style import DARK, plt, save


def text_width(text, size, **font):
    return (
        TextPath((0, 0), text, size=size, prop=FontProperties(family="STIXGeneral", **font))
        .get_extents()
        .width
    )


class Page:
    """`under` holds shapes below the axes, `over` text and shapes above them."""

    def __init__(self, width, height):
        self.w, self.h = width, height
        self.fig = plt.figure(figsize=(width / 72, height / 72))
        self.under, self.over = self._layer(0), self._layer(20)

    def _layer(self, zorder):
        ax = self.fig.add_axes([0, 0, 1, 1], zorder=zorder)
        ax.set(xlim=(0, self.w), ylim=(0, self.h))
        ax.axis("off")
        return ax

    def text(self, x, y, text, size=8, ha="left", **options):
        self.over.text(x, y, text, fontsize=size, ha=ha, va="baseline", **options)

    def vertical(self, x, y, text, size=8):
        self.text(x, y, text, size, "center", rotation=90, rotation_mode="anchor")

    def title(self, x, y, letter, text, size):
        self.text(x, y, f"$\\bf{{({letter})}}$ {text}", size, "center")

    def axes(self, x, y, w, h, xlim, ylim, xticks=(), yticks=(), box=False, line=0.7, zorder=5):
        ax = self.fig.add_axes([x / self.w, y / self.h, w / self.w, h / self.h], zorder=zorder)
        ax.set(xlim=xlim, ylim=ylim, xticks=xticks, yticks=yticks)
        ax.set_xticklabels([])
        ax.set_yticklabels([])
        ax.tick_params(length=2.3, width=0.6, color=DARK)
        for side, spine in ax.spines.items():
            spine.set_visible(box or side in ("left", "bottom"))
            spine.set_linewidth(line)
            spine.set_edgecolor(DARK)
        return ax

    def save(self, name):
        save(self.fig, name)
