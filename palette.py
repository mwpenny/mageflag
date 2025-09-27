import math

# The game stores flag pixels as UV coordinates into a palette texture.
#
# The palette below is not entirely accurate. The original texture has some
# bleeding between colors and they are not perfectly grid aligned.
#
# The main goal of this tool is to write flag images. Reading is secondary.
# Being inexact simplifies the logic while satisfying that goal, with the
# tradeoff that some flags created by other means may be saved incorrectly.
# This is only possible if colors near transitions are used. This is unlikely
# and nearby colors are similar anyway -- a literal edge case.

U_STRIDE = 0.143
V_STRIDE = 0.166

PALETTE = [
    [(0xcd, 0x54, 0x55), (0xcb, 0xa3, 0x15), (0xbb, 0xae, 0x08), (0x7b, 0xc2, 0x54), (0x0e, 0xbe, 0xbc), (0x7b, 0xaa, 0xcd), (0xc1, 0x30, 0xd4)],
    [(0xc6, 0x00, 0x00), (0xcd, 0x8e, 0x00), (0xbe, 0xb2, 0x00), (0x00, 0xc8, 0x00), (0x00, 0xc8, 0xc1), (0x00, 0x8a, 0xdf), (0xb6, 0x00, 0xdc)],
    [(0xc6, 0x00, 0x00), (0xcf, 0x6c, 0x00), (0xc1, 0xb0, 0x00), (0x00, 0xc2, 0x00), (0x00, 0xcd, 0xc8), (0x00, 0x00, 0xe5), (0x92, 0x00, 0xdf)],
    [(0x61, 0x00, 0x00), (0x6c, 0x2e, 0x00), (0x62, 0x62, 0x00), (0x00, 0x97, 0x00), (0x00, 0x78, 0x7d), (0x00, 0x07, 0xb9), (0x47, 0x00, 0xa3)],
    [(0x25, 0x02, 0x04), (0x35, 0x16, 0x00), (0x24, 0x21, 0x00), (0x00, 0x31, 0x00), (0x00, 0x26, 0x2b), (0x00, 0x0b, 0x52), (0x24, 0x00, 0x51)],
    [(0xe3, 0xe0, 0xe1), (0xd5, 0xd3, 0xd4), (0xbd, 0xbd, 0xba), (0xa4, 0xa5, 0xa0), (0x6a, 0x6e, 0x77), (0x29, 0x30, 0x33), (0x01, 0x02, 0x02)]
]

# Map palette indices to texture UV coordinates
PALETTE_UVS = []

def _build_palette_uv_lookup():
    lookup = []

    for row_idx, row in enumerate(PALETTE):
        for col_idx in range(len(row)):
            # Use center of color to avoid incorrect colors
            u = (col_idx * U_STRIDE) + (U_STRIDE / 2)
            v = (row_idx * V_STRIDE) + (V_STRIDE / 2)

            # V coordinate is relative to the bottom
            lookup.append((u, 1 - v))

    return lookup


def get_color(u, v):
    """
    Retrieve the palette color corresponding to given UV coordinates.

    Args:
        u: Palette texture U coordinate
        v: Palette texture V coordinate

    Returns:
        The palette color
    """

    row = math.floor(v / V_STRIDE)
    col = math.floor(u / U_STRIDE)

    # V coordinate is relative to the bottom
    return PALETTE[len(PALETTE) - row - 1][col]

def get_uv(index):
    """
    Retrieve the palette texture UV coordinates for the given palette index.

    Args:
        index: Palette index

    Returns:
        The palette texture UV coordinates
    """

    global PALETTE_UVS
    if not PALETTE_UVS:
        PALETTE_UVS = _build_palette_uv_lookup()

    return PALETTE_UVS[index]

def get_colors():
    """Return a list of all palette colors in index order."""

    return [color for row in PALETTE for color in row]
