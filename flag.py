from PIL import Image

import palette

class Flag:
    """Mage Arena flag reader/writer."""

    # Flag images are stored rotated 90 degrees clockwise
    _WIDTH  = 66
    _HEIGHT = 100
    _SIZE   = _WIDTH * _HEIGHT

    def __init__(self, data):
        self._data = data

    def to_image(self, image_path):
        """
        Write flag to an RGB image.

        Args:
            image_path: Path to destination image file
        """

        image = Image.new("RGB", (self._WIDTH, self._HEIGHT))

        for y in range(self._HEIGHT):
            for x in range(self._WIDTH):
                u, v = self._data[(y * self._WIDTH) + x]
                image.putpixel((x, y), palette.get_color(u, v))

        image \
            .rotate(90, expand=True) \
            .save(image_path)

    def serialize(self):
        """
        Encode flag to the binary format used by the game.

        Returns:
            Encoded flag data
        """

        # Comma-separated list of palette 'U:V' pairs, terminated by a null byte
        flag_str = ",".join([f"{u:.2f}:{v:.2f}" for (u, v) in self._data])
        return flag_str.encode("utf-8") + b"\x00"

    @classmethod
    def deserialize(cls, flag_bytes):
        """
        Decode flag data from the binary format used by the game.

        Args:
            flag_bytes: Encoded flag data

        Returns:
            Flag object
        """

        # Comma-separated list of palette 'U:V' pairs, terminated by a null byte
        flag_str = flag_bytes.decode("utf-8")[:-1]
        flag = flag_str.split(',')

        if len(flag) != cls._SIZE:
            raise ValueError(f"Invalid flag size. Expected {cls._SIZE} but was {len(flag)}.")

        return Flag([
            tuple(map(float, c.split(":")))
            for c in flag
        ])

    @classmethod
    def from_image(cls, image_path):
        """
        Create a flag using an RGB image.
        The image is automatically quantized, dithered, and resized.

        Args:
            image_path: Path to source image file

        Returns:
            Flag object
        """

        pal = Image.new("P", (0, 0))
        pal.putpalette(ch for col in palette.get_colors() for ch in col)

        with Image.open(image_path) as image:
            image = image \
                .convert("RGB") \
                .quantize(palette=pal, dither=Image.Dither.FLOYDSTEINBERG) \
                .rotate(-90, expand=1) \
                .resize((cls._WIDTH, cls._HEIGHT))

        # Convert pixels to UV coordinates
        return Flag([
            palette.get_uv(image.getpixel((x, y)))
            for y in range(image.height)
            for x in range(image.width)
        ])
