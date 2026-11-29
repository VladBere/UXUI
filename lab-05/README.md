# Squadly — ПР5: Hi-Fi прототип (Material Design 3) та оцінка GOMS / KLM

## Частина А — Hi-Fi прототип

5 екранів (390 × 844) за Material Design 3 з колірними ролями від фірмової палітри (ПР1) і 8pt-сіткою (ПР4):

| Файл | Екран |
|---|---|
| `hifi/h1-search.svg` | H1 · Пошук (головний) |
| `hifi/h2-results.svg` | H2 · Результати |
| `hifi/h3-lobby.svg` | H3 · Картка лобі |
| `hifi/h4-form.svg` | H4 · Нове оголошення |
| `hifi/h5-dialog.svg` | H5 · Діалог підтвердження |
| `hifi/states-matrix.svg` | матриця станів: enabled / hovered / focused / pressed / disabled |

Клікабельний прототип — у Figma, сторінка «ПР5 · Hi-Fi» (11 переходів). Знімки — у `figma/`, PNG-експорт — у `export/`.

## Частина Б — KLM, Фіттс, WCAG

`python src/klm.py` рахує:

- KLM для 2 задач у варіантах «до / після» (K = 0.28, P = 1.10, B = 0.10, H = 0.40, M = 1.35, R = 0.50 с) → `calc/klm.csv`;
- закон Фіттса MT = 0.05 + 0.21 · log₂(2D/W + 1) для 5 цілей;
- контраст WCAG 2.1 для 13 пар кольорів.

Усі результати — `calc/results.json`, графік — `export/klm-chart.png`.

| Задача | До | Після |
|---|---|---|
| Знайти лобі й приєднатися | 20.77 с | 6.10 с |
| Створити оголошення | 26.61 с | 16.14 с |

**Figma:** [Squadly — UI/UX, сторінка «ПР5 · Hi-Fi»](https://www.figma.com/design/zsr61czWpFp2zAr4y4kvyL/Squadly-%E2%80%94-UI-UX--%D0%91%D0%B5%D1%80%D0%B5%D0%B7%D0%B0-%D0%92.--621%D0%BF-?node-id=2-957)
