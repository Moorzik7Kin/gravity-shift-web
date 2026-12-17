# Gravity Shift — Web & School Edition (етап 1)

Що це: браузерна версія головного меню (меню, налаштування, скіни, гучність).
Світ Марса поки показує повідомлення «Демо-версія» — його перенесемо на етапі 2.

## Запуск на ПК (як звичайна гра)
    pip install pygame-ce
    python main.py

## Локальна перевірка веб-збірки (VS Code → Terminal)
    pip install pygbag
    cd  <папка, де лежить Gravity_Shift_Web>
    pygbag .        (термінал відкрито ВСЕРЕДИНІ папки з main.py)
Якщо pygbag скаржиться на кодування (Windows): спершу  $env:PYTHONUTF8 = "1"
Відкрий http://localhost:8000 . Перший запуск вантажить рантайм, потім натисни на сторінку (браузер вимагає клік для звуку).

## Публікація на GitHub Pages
1. Створи публічний репозиторій, наприклад `gravity-shift`.
2. Після `pygbag` вміст папки `Gravity_Shift_Web/build/web` (index.html, .apk, favicon) залий у репозиторій.
3. Settings → Pages → Branch: main, папка `/ (root)`.
4. Посилання: https://moorzik7kin.github.io/gravity-shift/

## Що змінено відносно оригіналу
- `main.py` = START_HERE.py: асинхронний цикл, без subprocess, фіксований розмір вікна 1280×720 у браузері.
- `core_v1/webcompat.py`: вбудований шрифт DejaVu Sans Mono (замість Consolas), заглушка colorama, збереження в localStorage.
- Музика: mp3 → ogg. Видалено MARS_world (крім картинок), save.json, __pycache__.
- classes.py не змінювався.

## Оптимізація (v2)
- У браузері гра малює прямо на полотно 1600x900 (без smoothscale кожного кадру).
- Зорі: colorkey+RLE замість SRCALPHA; невидимі «кімнати» меню не малюються.
- У тестовому прогоні кадр став приблизно у 5 разів швидшим (10.9 -> 2.1 мс).
