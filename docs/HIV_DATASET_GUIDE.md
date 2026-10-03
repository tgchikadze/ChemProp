# Руководство по работе с датасетом HIV в Chemprop

## Обзор

В библиотеке Chemprop **нет встроенных датасетов**, включая датасет HIV. Однако мы создали пример того, как работать с датасетом HIV, используя возможности Chemprop для загрузки и обработки молекулярных данных.

## Что мы сделали

### 1. Создали main.py с функциональностью для работы с HIV датасетом

Файл `main.py` содержит:

- **Импорт необходимых библиотек**: `chemprop`, `MoleculeDataset`, `pandas`
- **Создание примера датасета HIV**: функция `create_hiv_sample_dataset()`
- **Загрузка и исследование датасета**: функция `load_and_explore_hiv_dataset()`
- **Исследование возможностей Chemprop**: функция `explore_chemprop_capabilities()`

### 2. Структура датасета HIV

Наш пример датасета содержит:
- **SMILES строки** молекул (химические структуры)
- **Бинарную классификацию** активности против HIV (0 = неактивен, 1 = активен)

Пример данных:
```csv
smiles,HIV_active
CCO,0
CCCO,1
c1ccccc1,0
CC(C)O,1
CCCCCO,0
```

### 3. Ключевые функции

#### `create_hiv_sample_dataset()`
- Создает пример датасета с 10 молекулами
- Сохраняет данные в файл `data/hiv_sample.csv`
- Включает различные типы молекул (спирты, ароматические соединения)

#### `load_and_explore_hiv_dataset()`
- Загружает датасет с помощью `MoleculeDataset`
- Показывает информацию о молекулах
- Вычисляет статистику по активности

## Как использовать

### Запуск основного скрипта
```bash
# Активируйте виртуальное окружение
venv\Scripts\activate.bat

# Запустите main.py
python main.py
```

### Импорт в вашем коде
```python
import chemprop
from chemprop.data import MoleculeDataset
import pandas as pd

# Создание датасета
data = {
    'smiles': ['CCO', 'CCCO', 'c1ccccc1'],
    'HIV_active': [0, 1, 0]
}
df = pd.DataFrame(data)
df.to_csv('hiv_data.csv', index=False)

# Загрузка в Chemprop
dataset = MoleculeDataset('hiv_data.csv')
print(f"Загружено {len(dataset)} молекул")
```

## Реальный датасет HIV

Для работы с реальным датасетом HIV:

1. **Скачайте данные** с Zenodo: https://zenodo.org/records/10078142
2. **Распакуйте архив** `data.tar.gz`
3. **Найдите файл** `hiv.csv` в распакованной папке
4. **Используйте наш код** для загрузки и обработки

## Возможности Chemprop для работы с данными

### Основные классы:
- `MoleculeDataset` - загрузка молекулярных данных
- `MoleculeModel` - создание моделей для предсказания
- `MoleculeDataLoader` - загрузка данных для обучения

### Поддерживаемые форматы:
- CSV файлы с колонками `smiles` и целевыми значениями
- Множественные цели (target1, target2, ...)
- Классификация и регрессия

## Следующие шаги

1. **Загрузите реальный датасет HIV** с Zenodo
2. **Обучите модель** для предсказания активности против HIV
3. **Оцените качество** модели на тестовых данных
4. **Визуализируйте результаты** с помощью matplotlib/seaborn

## Полезные ссылки

- [Официальная документация Chemprop](https://chemprop.readthedocs.io/)
- [Датасет HIV на Zenodo](https://zenodo.org/records/10078142)
- [Примеры использования Chemprop](https://github.com/chemprop/chemprop)

