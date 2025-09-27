# MageFlag

## What Is This?

The game [Mage Arena](https://store.steampowered.com/app/3716600/Mage_Arena/)
allows players to draw their own team flags which appear in the game. The
current team flag can be saved and loaded again in future rounds, avoiding
the need to redraw it and enabling sharing.

Each player can only have one saved flag and the in-game editor is fairly
limited, making sharing detailed flags difficult.

This tool allows ~~my brother and I to continue a years-long inside joke~~
reading and writing the currently saved flag to and from standard image file
formats.

![Demo Image](images/demo.png)

## Setup

1. Install [Python](https://www.python.org/downloads/)
2. Clone the repository
    ```sh
    git clone https://github.com/mwpenny/mageflag
    ```
3. Install dependencies
    ```
    pip install -r requirements.txt
    ```

## Usage

### Read Current Flag

```sh
python mageflag.py read DEST_FILE
```

The image format is determined by the file extension.
For example, set `DEST_FILE` to `flag.png` for a PNG image.

### Write Current Flag

```sh
python mageflag.py write SOURCE_FILE
```

The game uses a very small color palette and resolution for flags.
This tool automatically reduces the resolution and number of colors
accordingly and applies dithering to minimize color banding.

To preview the modified image without updating the currently saved flag,
specify an additional argument for the destination file.

```sh
python mageflag.py write SOURCE_FILE DEST_FILE
```

## Technical Details and Caveats

Mage Arena encodes flag pixel data as UV coordinates into a palette texture.
This data is converted to a string and stored in the Windows registry.

The main goal of this tool is to write flag images. Reading is secondary.
To simplify the implementation, it does not use a palette texture and instead
contains its own palette which differs slightly from Mage Arena's. As a result,
if the currently saved flag uses colors located near transitions then it may be
retrieved with inaccurate colors. This is not possible for MageFlag-generated
flags and is unlikely in general.
