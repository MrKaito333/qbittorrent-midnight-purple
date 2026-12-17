#!/usr/bin/env python3
"""Pack config.json and stylesheet.qss into dist/midnight-purple.qbtheme.

Writes an uncompressed Qt binary resource (format version 1) so that it loads
on every platform. Qt's rcc may use zstd compression, which some qBittorrent
builds (including the Windows one) cannot read. Needs only Python 3.
"""
import struct
from pathlib import Path

ROOT = Path(__file__).resolve().parent
OUTPUT = ROOT / "dist" / "midnight-purple.qbtheme"
FILES = ("config.json", "stylesheet.qss")

DIRECTORY = 0x02
ANY_TERRITORY, C_LANGUAGE = 0, 1


def qt_hash(name):
    """The hash Qt uses to binary-search resource names."""
    h = 0
    for char in name:
        h = (h << 4) + ord(char)
        h ^= (h & 0xF0000000) >> 23
        h &= 0x0FFFFFFF
    return h


def build():
    icons = {path.name: path for path in (ROOT / "icons").glob("*.svg")}
    contents = {name: ROOT / name for name in FILES}
    contents["icons"] = icons

    data, names = bytearray(), bytearray()

    def add_name(name):
        offset = len(names)
        names.extend(struct.pack(">HI", len(name), qt_hash(name)))
        names.extend(name.encode("utf-16-be"))
        return offset

    # qBittorrent mounts the whole resource at :/uitheme, so there must be no
    # "uitheme" folder inside it. Nodes are laid out breadth-first, which keeps
    # each folder's children next to each other.
    nodes = [("", contents)]
    tree = bytearray()

    for index, (name, item) in enumerate(nodes):  # nodes grows while we walk
        name_offset = add_name(name) if index else 0
        if isinstance(item, dict):
            # Qt expects siblings to be ordered by name hash.
            children = sorted(item.items(), key=lambda child: qt_hash(child[0]))
            tree += struct.pack(">IHII", name_offset, DIRECTORY,
                                len(children), len(nodes))
            nodes.extend(children)
        else:
            # Normalize line endings so every OS produces the same file.
            content = item.read_bytes().replace(b"\r\n", b"\n")
            tree += struct.pack(">IHHHI", name_offset, 0,
                                ANY_TERRITORY, C_LANGUAGE, len(data))
            data += struct.pack(">I", len(content)) + content

    header_size = 20
    data_offset = header_size
    names_offset = data_offset + len(data)
    tree_offset = names_offset + len(names)
    header = b"qres" + struct.pack(">IIII", 1, tree_offset, data_offset, names_offset)

    OUTPUT.parent.mkdir(exist_ok=True)
    OUTPUT.write_bytes(header + data + names + tree)
    print(f"Built {OUTPUT} ({OUTPUT.stat().st_size} bytes)")


if __name__ == "__main__":
    build()
