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

python bp.py --argument

| Аргумент | Тип | Default | Описание |
|----------|-----|---------|----------|
| `--pages` | int | 2 | Сколько страниц парсить |
| `--filename` | str | data | Имя файла без расширения |
| `--format` | str | json | json, csv или both |

```PS

- python bp.py _Чистый запуск, (2 страницы, формат JSON)_
- python bp.py --pages 10 _(Парсинг 10 страниц)_
- python bp.py --format csv _(Сохранить в формате CSV)_
- python bp.py --format both _(Сохранить в оба формата)_
- python bp.py --filename my_books _(Своё имя файла)_                 

```



## Требования

- Python 3.7+
- Зависимости указаны в `requirements.txt`

## Лицензия

MIT

## Автор

angel.dll
