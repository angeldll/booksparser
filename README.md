![Python](https://img.shields.io/badge/python-3.10+-blue)
![License](https://img.shields.io/badge/license-MIT-green)
![requests](https://img.shields.io/badge/requests-2.34.2-blue)
![beautifulsoup4](https://img.shields.io/badge/beautifulsoup4-4.15.0-orange)
# BooksParser

Парсер для извлечения и обработки информации о книгах.

## Описание

BooksParser — это инструмент для автоматической обработки и парсинга данных о книгах из различных источников.

## Возможности

- Парсинг любого количества страниц
- Сохранение в JSON, CSV или оба формата сразу
- Удобный CLI через argparse
- Настройка имени выходного файла

## Установка

```bash
git clone https://github.com/angeldll/booksparser
cd booksparser
pip install -r requirements.txt
```

## Использование

| Аргумент | Тип | Default | Описание |
|----------|-----|---------|----------|
| `--pages` | int | 2 | Сколько страниц парсить |
| `--filename` | str | data | Имя файла без расширения |
| `--format` | str | json | json, csv или both |

# Чистый запуск (2 страницы, формат JSON)
```bash
python bp.py 
```
# Парсинг 10 страниц
```bash
python bp.py --pages 10 
```
# Сохранение результата в формате CSV
```bash
python bp.py --format csv 
```
# Сохранение результата и в формате CSV и в формате JSON
```bash
python bp.py --format both 
```
# Выбор названия файла сохранения
```bash
python bp.py --filename my_books
```                 

## Требования

- Python 3.10+
- Зависимости указаны в `requirements.txt`

## Лицензия

MIT

## Автор

angel.dll
