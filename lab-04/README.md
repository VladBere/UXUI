# Squadly — ПР4: компонування UI та вайрфрейми

Lo-Fi вайрфрейми 4 ключових екранів Squadly у двох версіях (mobile 390 × 844 і desktop 1440 × 1024) на 8pt-сітці, а також клікабельний прототип у Figma.

## Екрани

| Mobile | Desktop | Тип екрана |
|---|---|---|
| `m1-search` | `d1-search` | головний (пошук і рекомендації) |
| `m2-results` | `d2-results` | список / каталог лобі |
| `m3-lobby` | `d3-lobby` | детальна картка лобі |
| `m4-form` | `d4-form` | форма «Нове оголошення» |

## Сітки

- **Mobile:** 4 колонки, поля 16, проміжки 16 + базова сітка 8 px.
- **Desktop:** бічна панель 240 px, контент 1104 px = 12 колонок × 70 px, проміжки 24 px, відступ зліва 288 px + базова сітка 8 px.
- Усі розміри й відступи кратні 8 (мікровідступи — 4).

## Структура

```
lab-04/
  wireframes/   SVG-вайрфрейми (вставляються у Figma через Ctrl+V)
  export/       PNG-експорт екранів і накладки аналізу (гештальт, Z, F)
  figma/        знімки екрана з Figma: сітки, прототип
  src/          генератор вайрфреймів (Python): wf.py, screens.py, analysis.py
```

Перегенерувати SVG: `python src/screens.py`.

## Figma

Файл «Squadly — UI/UX», сторінка «ПР4 · Wireframes»: 8 фреймів із сітками та 8 переходами прототипу (Prototype → Flow 1).

**Figma:** [Squadly — UI/UX, сторінка «ПР4 · Wireframes»](https://www.figma.com/design/zsr61czWpFp2zAr4y4kvyL/Squadly-%E2%80%94-UI-UX--%D0%91%D0%B5%D1%80%D0%B5%D0%B7%D0%B0-%D0%92.--621%D0%BF-?node-id=2-364)
