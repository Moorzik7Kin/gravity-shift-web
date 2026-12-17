"""
Web & School Edition: шар сумісності.

Імпортується ПЕРШИМ, до core_v1.classes. Робить три речі, щоб решта коду
гри працювала без змін і в браузері (pygbag), і на звичайному ПК:

1. Шрифти. У браузері немає системних шрифтів (Consolas тощо), тому
   pygame.font.SysFont підміняється на вбудований DejaVu Sans Mono
   (є кирилиця та стрілки). Так вигляд однаковий на будь-якому ПК.
2. colorama. Кольорові логи в консолі в браузері не потрібні. Якщо colorama
   не встановлена, підставляється заглушка з порожніми рядками.
3. Збереження. У браузері файли не живуть між сесіями, тому там
   використовується localStorage; на ПК - звичайний файл save.json.
"""
import os
import sys
import types

import pygame

IS_WEB = sys.platform == "emscripten"

_BASE_DIR = os.path.dirname(os.path.abspath(__file__))
_FONT_DIR = os.path.join(_BASE_DIR, "Resources", "Fonts")
_FONT_REGULAR = os.path.join(_FONT_DIR, "DejaVuSansMono.ttf")
_FONT_BOLD = os.path.join(_FONT_DIR, "DejaVuSansMono-Bold.ttf")


# ---------------------------------------------------------------- colorama
def _install_colorama_stub():
    class _Empty:
        def __getattr__(self, _name):
            return ""

    stub = types.ModuleType("colorama")
    stub.Fore = _Empty()
    stub.Back = _Empty()
    stub.Style = _Empty()
    stub.init = lambda *a, **k: None
    sys.modules["colorama"] = stub


if IS_WEB:
    # У браузері ANSI-кольори не мають сенсу - завжди заглушка.
    _install_colorama_stub()
else:
    try:
        import colorama  # noqa: F401
    except ImportError:
        _install_colorama_stub()


# ------------------------------------------------------------------ шрифти
_original_sysfont = pygame.font.SysFont


def _bundled_sysfont(name=None, size=20, bold=False, italic=False):
    path = _FONT_BOLD if bold else _FONT_REGULAR
    if os.path.exists(path):
        return pygame.font.Font(path, int(size))
    return _original_sysfont(name, size, bold=bold, italic=italic)


pygame.font.SysFont = _bundled_sysfont


# -------------------------------------------------------------- збереження
_STORAGE_KEY = "gravity_shift_save_v1"


def read_save_text(file_path):
    """Повертає текст збереження або None, якщо його немає."""
    if IS_WEB:
        try:
            from platform import window  # pygbag: доступ до JS
            value = window.localStorage.getItem(_STORAGE_KEY)
            return str(value) if value else None
        except Exception:
            return None
    if os.path.exists(file_path):
        with open(file_path, "r", encoding="utf-8") as f:
            return f.read()
    return None


def write_save_text(file_path, text):
    if IS_WEB:
        try:
            from platform import window
            window.localStorage.setItem(_STORAGE_KEY, text)
        except Exception:
            pass  # без збереження гра все одно працює
        return
    with open(file_path, "w", encoding="utf-8") as f:
        f.write(text)
