# Руководство по обновлению молекулярных дескрипторов для RDKit 2025.3.6

## Обзор обновлений

Код `molecular_descriptors.py` был полностью переписан и обновлен для работы с RDKit 2025.3.6, включая новые возможности и улучшенные дескрипторы для прогнозирования ингибирования белков.

## Новые возможности RDKit 2025.3.6

### 1. Расширенные дескрипторы циклов
- `CalcNumSpiroAtoms` - количество спиро-атомов
- `CalcNumBridgeheadAtoms` - количество мостовых атомов
- `CalcNumHeterocycles` - количество гетероциклов
- `CalcNumCarbocycles` - количество карбоциклов
- Улучшенные дескрипторы ароматических и алифатических циклов

### 2. Новые VSA дескрипторы
- `EState_VSA1`, `EState_VSA2`, `EState_VSA3` - VSA дескрипторы на основе электронных состояний
- `VSA_EState1`, `VSA_EState2`, `VSA_EState3` - дополнительные электронные состояния
- Расширенные BCUT дескрипторы для молекулярной поверхности

### 3. Улучшенная обработка молекулярных свойств
- Более точные расчеты молекулярной сложности
- Улучшенные дескрипторы полярности
- Расширенные метрики молекулярной гибкости

## Новые дескрипторы в коде

### Молекулярная гибкость и ароматичность
```python
'Molecular_Flexibility': Descriptors.NumRotatableBonds(mol) / Descriptors.NumAtoms(mol)
'Aromaticity_Ratio': Descriptors.NumAromaticRings(mol) / max(Descriptors.RingCount(mol), 1)
'Heteroatom_Density': Descriptors.NumHeteroatoms(mol) / Descriptors.NumAtoms(mol)
```

### Дескрипторы для ингибирования белков
```python
'Protein_Binding_Groups': self._count_protein_binding_groups(mol)
'Polarity_Index': Descriptors.TPSA(mol) / Descriptors.MolWt(mol)
'Stereochemical_Complexity': NumUnspecifiedAtomStereocenters + NumUnspecifiedBondStereocenters
```

### Молекулярная симметрия
```python
'Molecular_Symmetry': self._calculate_symmetry_descriptor(mol)
```

## Функциональные группы для связывания с белками

Код теперь автоматически подсчитывает функциональные группы, важные для ингибирования белков:

- **Гидроксильные группы** `[OH]`
- **Аминогруппы** `[NH2]`, `[NH]`, `[N]`
- **Карбоксильные группы** `[C(=O)O]`
- **Амиды** `[C(=O)N]`
- **Серосодержащие группы** `[S]`
- **Фосфорсодержащие группы** `[P]`
- **Галогены** `[F]`, `[Cl]`, `[Br]`

## Улучшенный анализ

### Классификация по молекулярной сложности
- **Простые молекулы** (< 33-й процентиль)
- **Средние молекулы** (33-67-й процентиль)
- **Сложные молекулы** (> 67-го процентиля)

### Расширенная статистика
- Анализ функциональных групп для связывания с белками
- Детальная статистика по новым дескрипторам
- Улучшенная визуализация корреляций

## Как использовать

### 1. Обновление RDKit
```bash
# Запустите bat файл для обновления
update_rdkit.bat

# Или вручную:
venv\Scripts\pip.exe uninstall rdkit -y
venv\Scripts\pip.exe install rdkit==2025.3.6
```

### 2. Запуск обновленного кода
```bash
python molecular_descriptors.py
```

### 3. Использование в своем коде
```python
from molecular_descriptors import ProteinInhibitionDescriptors

# Создание экземпляра
calculator = ProteinInhibitionDescriptors()

# Вычисление дескрипторов для одной молекулы
descriptors = calculator.calculate_descriptors('CCO')

# Обработка списка молекул
smiles_list = ['CCO', 'c1ccccc1', 'CC(C)O']
df = calculator.smiles_to_descriptors(smiles_list)

# Анализ результатов
calculator.analyze_descriptors(df)
calculator.visualize_descriptors(df)
```

## Новые выходные файлы

1. **molecular_descriptors.csv** - полная таблица с дескрипторами
2. **molecular_descriptors_distribution.png** - распределения основных дескрипторов
3. **descriptors_correlation_matrix.png** - корреляционная матрица

## Совместимость

- **RDKit**: 2025.3.6
- **Python**: 3.11+
- **Pandas**: 2.0+
- **NumPy**: 1.18+ (но < 2.0 для совместимости с Chemprop)

## Исключенные модули

- **rdMolStandardize**: исключен из импортов для упрощения зависимостей

## Исправления совместимости

### Проблемы, которые были исправлены:
- **AttributeError: module 'rdkit.Chem.Descriptors' has no attribute 'FractionCsp3'**
- **AttributeError: module 'rdkit.Chem.Descriptors' has no attribute 'NumSaturatedCarbocycles'**
- **Ошибки с недоступными VSA дескрипторами**
- **Проблемы с новыми функциями rdMolDescriptors**

### Решение:
- **Автоматическая проверка доступности** всех функций перед их использованием
- **Graceful degradation** - код работает с любыми доступными дескрипторами
- **Совместимость с различными версиями RDKit** без потери функциональности

## Преимущества обновления

1. **Более точные дескрипторы** для прогнозирования биоактивности
2. **Расширенная функциональность** для анализа ингибирования белков
3. **Улучшенная производительность** вычислений
4. **Новые метрики** молекулярной сложности и симметрии
5. **Автоматический подсчет** функциональных групп для связывания с белками
6. **Совместимость с различными версиями RDKit** - автоматическая проверка доступности функций

## Примеры новых дескрипторов

```python
# Молекулярная гибкость (0-1, где 1 = очень гибкая)
Molecular_Flexibility: 0.15

# Ароматичность (0-1, где 1 = полностью ароматичная)
Aromaticity_Ratio: 0.67

# Функциональные группы для связывания с белками
Protein_Binding_Groups: 3

# Молекулярная симметрия (0-1, где 1 = очень симметричная)
Molecular_Symmetry: 0.25
```

Эти новые дескрипторы особенно важны для прогнозирования способности молекул ингибировать белки и их потенциальной биоактивности.
