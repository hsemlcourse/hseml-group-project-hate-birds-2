[![Review Assignment Due Date](https://classroom.github.com/assets/deadline-readme-button-22041afd0340ce965d47ae6ef1cefeee28c7c493a6346c4f15d667ab976d596c.svg)](https://classroom.github.com/a/kOqwghv0)
# ML Project — [Название проекта]

**Студент:** [Молчанов Дмитрий Сергеевич / 184]

**Группа:** [БИВ238]


## Оглавление

1. [Описание задачи](#описание-задачи)
2. [Структура репозитория](#структура-репозитория)
3. [Запуски](#быстрый-старт)
4. [Данные](#данные)
5. [Результаты](#результаты)
7. [Отчёт](#отчёт)


## Описание задачи

Необходимо предсказать глобальные продажи видеоигр на основе жанра, платформы, издателя и других факторов

**Задача:** [Регрессия]

**Датасет:** [Video Game Sales https://www.kaggle.com/datasets/gregorut/videogamesales?resource=download]

**Целевая метрика:** [RMSE]


## Структура репозитория
Опишите структуру проекта, сохранив при этом верхнеуровневые папки. Можно добавить новые при необходимости.
```
hseml-group-projext-hate-birds-2/
│
├── .venv/
│   ├── data/
│   │   ├── raw/
│   │   └── processed/
│   │
│   ├── models/
│   │
│   ├── src/
│   │   ├── config.py
│   │   ├── data.py
│   │   ├── features.py
│   │   ├── train.py
│   │   ├── evaluate.py
│   │   └── utils.py
│   │
│   └── main.py
│
├── requirements.txt
├── Dockerfile
├── .flake8
└── README.md
```

## Запуск проекта

```bash
# 1. Клонировать репозиторий
git clone https://github.com/hsemlcourse/hseml-group-project-hate-birds-2.git
cd hseml-group-projext-hate-birds-2

# 2. Создать виртуальное окружение
python -m venv .venv

# 3. Активировать окружение
# Linux/macOS
source .venv/bin/activate

# Windows
.venv\Scripts\activate

# 4. Установить зависимости
pip install -r requirements.txt

# 5. Добавить датасет
# Скачайте vgsales.csv и поместите его в:
# data/raw/vgsales.csv

# 6. Запустить проект
python main.py
```


## Данные
- `data/raw/` — исходные файлы
- `data/processed/` — предобработанные данные


## Результаты
| Модель   | RMSE     | MAE      | Примечание    |
| -------- | -------- | -------- | ------------- |
| Baseline | —        | —        | —             |
| gb       | 0.024653 | 0.012272 | Лучшая модель |
| xgb      | 0.031974 | 0.008845 |               |
| rf       | 0.034744 | 0.009362 |               |
| knn      | 0.163344 | 0.105781 |               |
| linear   | 0.345528 | 0.137784 |               |
| ridge    | 0.346097 | 0.137563 |               |

Лучшая модель: gb
## Отчёт

Финальный отчёт: [`report/report.md`](report/report.md)
