#!/usr/bin/env python3

import argparse
import winreg

from flag import Flag

REG_KEY_GAME   = r"SOFTWARE\jrsjams\MageArena"
REG_VALUE_FLAG = r"flagGrid_h3042110417"

def get_current_flag():
    try:
        with winreg.OpenKey(winreg.HKEY_CURRENT_USER, REG_KEY_GAME) as key:
            value, type = winreg.QueryValueEx(key, REG_VALUE_FLAG)
    except:
        raise FileNotFoundError("No flag data found.")

    if type != winreg.REG_BINARY:
        raise TypeError("Flag data is not binary.")

    return value

def set_current_flag(flag_bytes):
    with winreg.CreateKeyEx(winreg.HKEY_CURRENT_USER, REG_KEY_GAME) as key:
        winreg.SetValueEx(key, REG_VALUE_FLAG, 0, winreg.REG_BINARY, flag_bytes)

def get_args():
    parser = argparse.ArgumentParser(
        prog="mageflag",
        description="Reads and writes Mage Arena flag images"
    )

    subparsers = parser.add_subparsers(required=True, dest="command")

    read = subparsers.add_parser("read",  help="save current flag")
    read.add_argument(
        "DEST_FILE",
        help="image file to save current flag into"
    )

    write = subparsers.add_parser("write", help="update current flag")
    write.add_argument(
        "SOURCE_FILE",
        help="image file to use as current flag"
    )
    write.add_argument(
        "DEST_FILE", nargs="?",
        help="if specified, image file to save new flag into instead of applying it"
    )

    return parser.parse_args()

if __name__ == "__main__":
    args = get_args()

    if args.command == "read":
        Flag.deserialize(get_current_flag()).to_image(args.DEST_FILE)
    elif args.command == "write":
        flag = Flag.from_image(args.SOURCE_FILE)

        if args.DEST_FILE:
            # Dry run
            flag.to_image(args.DEST_FILE)
        else:
            set_current_flag(flag.serialize())
