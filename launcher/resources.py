"""Поиск собственных ресурсов лаунчера (шрифты, иконки, картинки).

Обычный запуск из исходников: ресурсы лежат рядом с кодом (launcher/) или в assets/ репозитория.
Сборка PyInstaller (--onefile/--onedir): ресурсы упакованы внутрь и доступны через sys._MEIPASS.
"""
import sys
from pathlib import Path


def base_dir() -> Path:
    """Корень ресурсов: _MEIPASS в замороженной сборке, иначе папка этого модуля."""
    meipass = getattr(sys, "_MEIPASS", None)
    if meipass:
        return Path(meipass)
    return Path(__file__).resolve().parent


def _candidates(name: str):
    base = base_dir()
    yield base / name
    yield base / "assets" / name
    if not getattr(sys, "frozen", False):
        # разработка из репозитория: assets/ лежит на уровень выше launcher/
        yield base.parent / "assets" / name
        yield base.parent / name


def find_resource(*names: str):
    """Первый существующий файл из списка относительных имён или None."""
    for name in names:
        for cand in _candidates(name):
            if cand.is_file():
                return cand
    return None


def find_dir(name: str):
    """Первая существующая папка ресурса (например 'fonts') или None."""
    base = base_dir()
    for cand in (base / name, base / "assets" / name):
        if cand.is_dir():
            return cand
    if not getattr(sys, "frozen", False):
        cand = base.parent / name
        if cand.is_dir():
            return cand
    return None
