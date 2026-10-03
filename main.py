#!/usr/bin/env python3
"""
Основной файл для работы с датасетом HIV в Chemprop
"""

import chemprop
from chemprop.data import MoleculeDataset
import pandas as pd
import os

def main():
    """Основная функция для работы с датасетом HIV"""
    print("Работа с датасетом HIV в Chemprop")
    print("=" * 40)
    
    # Проверяем версию chemprop
    print(f"Версия Chemprop: {chemprop.__version__}")
    
    # Создаем пример датасета HIV
    create_hiv_sample_dataset()
    
    # Загружаем и работаем с датасетом
    load_and_explore_hiv_dataset()

def create_hiv_sample_dataset():
    """Создает пример датасета HIV"""
    print("\n=== Создание примера датасета HIV ===")
    
    # Пример данных HIV (бинарная классификация активности против HIV)
    hiv_data = {
        'smiles': [
            'CCO',  # этанол
            'CCCO', # пропанол  
            'c1ccccc1', # бензол
            'CC(C)O', # изопропанол
            'CCCCCO', # пентанол
            'CC(C)(C)O', # трет-бутанол
            'c1ccc(cc1)O', # фенол
            'CCc1ccccc1', # этилбензол
            'CC(C)CO', # изобутанол
            'c1ccc2ccccc2c1' # нафталин
        ],
        'HIV_active': [0, 1, 0, 1, 0, 0, 1, 0, 1, 0]  # 0 = неактивен, 1 = активен против HIV
    }
    
    df = pd.DataFrame(hiv_data)
    print("Пример данных HIV:")
    print(df)
    
    # Создаем директорию data если её нет
    os.makedirs('data', exist_ok=True)
    
    # Сохраняем в файл
    output_file = 'data/hiv_sample.csv'
    df.to_csv(output_file, index=False)
    print(f"\nДанные сохранены в {output_file}")
    
    return output_file

def load_and_explore_hiv_dataset():
    """Загружает и исследует датасет HIV"""
    print("\n=== Загрузка и исследование датасета HIV ===")
    
    file_path = 'data/hiv_sample.csv'
    
    if not os.path.exists(file_path):
        print(f"Файл {file_path} не найден!")
        return None
    
    try:
        # Загружаем датасет с помощью MoleculeDataset
        dataset = MoleculeDataset(file_path)
        print(f"✅ Датасет успешно загружен!")
        print(f"Количество молекул: {len(dataset)}")
        
        # Показываем информацию о молекулах
        print(f"\nИнформация о молекулах:")
        for i, mol in enumerate(dataset[:3]):  # Показываем первые 3 молекулы
            print(f"  Молекула {i+1}:")
            print(f"    SMILES: {mol.smiles}")
            print(f"    HIV активность: {mol.targets[0] if mol.targets else 'N/A'}")
        
        # Статистика по активности
        targets = [mol.targets[0] for mol in dataset if mol.targets]
        active_count = sum(targets)
        inactive_count = len(targets) - active_count
        
        print(f"\nСтатистика активности:")
        print(f"  Активных против HIV: {active_count}")
        print(f"  Неактивных: {inactive_count}")
        print(f"  Процент активных: {active_count/len(targets)*100:.1f}%")
        
        return dataset
        
    except Exception as e:
        print(f"❌ Ошибка загрузки датасета: {e}")
        return None

def explore_chemprop_capabilities():
    """Исследует возможности chemprop"""
    print("\n=== Возможности Chemprop ===")
    
    try:
        # Проверяем доступные модули
        import chemprop.data
        print("Доступные модули в chemprop.data:")
        modules = [attr for attr in dir(chemprop.data) if not attr.startswith('_')]
        print(f"  {', '.join(modules[:10])}...")  # Показываем первые 10
        
        # Проверяем MoleculeDataset
        from chemprop.data import MoleculeDataset
        print(f"\nMoleculeDataset доступен для загрузки данных")
        
        # Проверяем модели
        from chemprop.models import MoleculeModel
        print(f"MoleculeModel доступен для создания моделей")
        
    except Exception as e:
        print(f"Ошибка при исследовании возможностей: {e}")

if __name__ == "__main__":
    main()
    explore_chemprop_capabilities()

