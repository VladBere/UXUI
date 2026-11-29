# ПР6 — Компонентний інтерфейс у Figma та usability-тестування

Squadly — застосунок для пошуку однодумців, щоб грати разом.

## Частина А — компоненти (Figma, сторінка «ПР6 · Components»)

- **Button** — Component Set з варіантами `State = Default / Hover / Pressed / Disabled` і текстовою властивістю `Label`.
- **Lobby card** — компонент на вкладеному Auto Layout (padding 16, gap 8), Footer = Fill, усередині інстанс Button.
- **Figma Issue** — інстанси шириною 358 / 260 / 480 px і демонстрація помилки «Footer = Fixed 221».

| Файл | Що всередині |
|---|---|
| `figma/01-button-variants.jpg` | набір варіантів Button і його властивості |
| `figma/02-lobby-card-component.jpg` | головний компонент Lobby card, параметри Auto Layout |
| `figma/03-figma-issue-resize.jpg` | поведінка Fill / Hug / Fixed при ресайзі |

## Частина Б — usability-тестування

| Файл | Що всередині |
|---|---|
| `testing/test-plan.md` | мета, учасники, протокол Think Aloud, завдання T1–T3, SUS |
| `testing/observation-form.md` | бланк спостереження для одного респондента |
| `testing/usability-metrics.xlsx` | Completion Rate, Time on Task, SUS, 95 % ДІ, SUM — рахуються формулами |
| `build_metrics.py` | скрипт, що генерує таблицю розрахунків |

## Просунутий рівень

- `i18n/i18n-check.html`, `export/i18n-rtl-check.png` — картка лобі українською, німецькою, арабською (RTL), з довгим текстом і на ширині 320 px.
- Довірчі інтервали (adjusted Wald, t-розподіл) і SUM — в аркуші «Підсумок» таблиці метрик.

**Figma:** [Squadly — UI/UX, сторінка «ПР6 · Components»](https://www.figma.com/design/zsr61czWpFp2zAr4y4kvyL/Squadly-%E2%80%94-UI-UX--%D0%91%D0%B5%D1%80%D0%B5%D0%B7%D0%B0-%D0%92.--621%D0%BF-?node-id=2-958)
