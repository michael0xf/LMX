# TEMPORARY — host adapter for the local Linux application list.
"""Read display metadata only. An entry is an opaque reference, never an Exec command."""
import base64
import configparser
from dataclasses import dataclass
from pathlib import Path
import re


@dataclass(frozen=True)
class Application:
    label: str
    launcher: Path
    icon: str
    image: str


def asset(root, file, maximum):
    # Desktop files and icons may be symlinks. Follow only within this tree.
    try:
        path = file.resolve(strict=True)
        if path.is_relative_to(root.resolve(strict=True)) and path.is_file():
            with path.open('rb') as stream:
                data = stream.read(maximum + 1)
            if len(data) <= maximum:
                return data
    except (OSError, RuntimeError):
        pass
    return b''


def thumbnail(root, icon):
    if not re.fullmatch(r'[A-Za-z0-9][A-Za-z0-9_+.-]{0,127}', icon):
        return ''
    name = icon.removesuffix('.png') + '.png'
    for side in (32, 48, 24, 22, 16, 64, 96, 128):
        data = asset(root, root / f'{side}x{side}' / 'apps' / name, 65536)
        if (len(data) >= 33 and data[:8] == b'\x89PNG\r\n\x1a\n'
                and data[12:16] == b'IHDR'
                and all(0 < int.from_bytes(data[i:i+4], 'big') <= 128 for i in (16, 20))):
            return base64.b64encode(data).decode('ascii')
    return ''


def applications(directory=Path('/usr/share/applications'), icons=Path('/usr/share/icons/hicolor')):
    rows = []
    for path in directory.glob('*.desktop'):
        data = asset(directory, path, 131072)
        if not data or not path.name.isprintable():
            continue
        try:
            parser = configparser.ConfigParser(interpolation=None, strict=False)
            parser.optionxform = str
            parser.read_string(data.decode('utf-8'))
            entry = parser['Desktop Entry']
            if entry.get('Type') != 'Application' or any(
                    entry.getboolean(flag, False) for flag in ('Hidden', 'NoDisplay')):
                continue
            name = (entry.get('Name[ru]') or entry.get('Name') or '').strip()
            if not name or len(name) > 160 or not name.isprintable():
                continue
            icon = entry.get('Icon', '')
            if not icon.isprintable() or len(icon) > 128:
                icon = ''
            rows.append(Application(name, path, icon, thumbnail(icons, icon)))
        except (ValueError, KeyError, configparser.Error):
            continue
    return sorted(rows, key=lambda app: (not app.image, app.label.casefold(), app.launcher.name))
