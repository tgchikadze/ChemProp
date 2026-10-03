#!/usr/bin/env python3
"""
Комплексная проверка работоспособности виртуальной среды и всех установленных пакетов
"""

import sys
import subprocess

def check_python_version():
    """Проверяет версию Python"""
    print("=== Проверка Python ===")
    print(f"Python версия: {sys.version}")
    print(f"Python путь: {sys.executable}")
    print(f"Версия Python: {sys.version_info.major}.{sys.version_info.minor}.{sys.version_info.micro}")
    
    if sys.version_info >= (3, 11):
        print("✅ Python версия совместима с Chemprop 2.1")
    else:
        print("⚠️ Python версия может быть несовместима с некоторыми пакетами")
    
    print()

def test_basic_packages():
    """Тестирует основные пакеты для работы с данными"""
    print("=== Тестирование основных пакетов ===")
    
    packages = [
        ("pandas", "pd"),
        ("numpy", "np"),
        ("scipy", "scipy"),
        ("matplotlib", "plt"),
        ("seaborn", "sns"),
        ("sklearn", "sklearn"),
        ("torch", "torch"),
        ("torchvision", "torchvision"),
        ("torchaudio", "torchaudio")
    ]
    
    for package, alias in packages:
        try:
            module = __import__(package)
            version = getattr(module, '__version__', 'unknown')
            print(f"✅ {package} {version}")
        except ImportError as e:
            print(f"❌ {package}: {e}")
    
    print()

def test_chemprop_v2():
    """Тестирует Chemprop 2.1"""
    print("=== Тестирование Chemprop 2.1 ===")
    
    try:
        import chemprop
        print(f"✅ Chemprop {chemprop.__version__}")
        
        # Проверяем основные компоненты
        from chemprop.models import MoleculeModel
        from chemprop.data import MoleculeDataLoader, MoleculeDataset
        print("✅ Основные компоненты Chemprop импортированы")
        
        # Проверяем Lightning
        try:
            import lightning
            print(f"✅ Lightning {lightning.__version__}")
        except ImportError as e:
            print(f"❌ Lightning: {e}")
        
        # Проверяем RDKit
        try:
            from rdkit import Chem
            print("✅ RDKit импортирован")
            
            # Тестируем создание молекулы
            mol = Chem.MolFromSmiles('CCO')
            if mol:
                print("✅ Создание молекулы из SMILES работает")
            else:
                print("❌ Ошибка создания молекулы")
                
        except ImportError as e:
            print(f"❌ RDKit: {e}")
        
    except ImportError as e:
        print(f"❌ Chemprop: {e}")
    
    print()

def test_functionality():
    """Тестирует базовую функциональность"""
    print("=== Тестирование функциональности ===")
    
    try:
        import pandas as pd
        import numpy as np
        import torch
        
        # Тест pandas
        df = pd.DataFrame({'A': [1, 2, 3], 'B': [4, 5, 6]})
        print("✅ Создание DataFrame с pandas")
        
        # Тест numpy
        arr = np.array([1, 2, 3, 4, 5])
        print("✅ Создание массива с numpy")
        
        # Тест PyTorch
        tensor = torch.randn(3, 4)
        print("✅ Создание тензора с PyTorch")
        
        # Тест matplotlib
        import matplotlib.pyplot as plt
        plt.figure(figsize=(6, 4))
        plt.plot([1, 2, 3], [1, 4, 2])
        plt.title("Тест matplotlib")
        plt.savefig("test_plot.png", dpi=100, bbox_inches='tight')
        plt.close()
        print("✅ Создание графика с matplotlib")
        
        # Тест химических данных
        try:
            from rdkit import Chem
            mol = Chem.MolFromSmiles('CCO')
            if mol:
                print("✅ Работа с химическими структурами")
        except:
            print("⚠️ Химические структуры недоступны")
        
    except Exception as e:
        print(f"❌ Ошибка функциональности: {e}")
    
    print()

def check_installed_packages():
    """Показывает список установленных пакетов"""
    print("=== Установленные пакеты ===")
    
    try:
        result = subprocess.run([sys.executable, "-m", "pip", "list"], 
                              capture_output=True, text=True, check=True)
        
        lines = result.stdout.strip().split('\n')[2:]  # Пропускаем заголовки
        important_packages = [
            'pandas', 'numpy', 'scipy', 'matplotlib', 'seaborn', 
            'scikit-learn', 'torch', 'torchvision', 'torchaudio',
            'chemprop', 'rdkit', 'lightning'
        ]
        
        print("Ключевые пакеты:")
        for line in lines:
            package_name = line.split()[0].lower()
            if any(important in package_name for important in important_packages):
                print(f"  {line}")
        
        print(f"\nВсего установлено пакетов: {len(lines)}")
        
    except Exception as e:
        print(f"❌ Ошибка получения списка пакетов: {e}")
    
    print()

def main():
    """Основная функция проверки"""
    print("🔍 КОМПЛЕКСНАЯ ПРОВЕРКА ВИРТУАЛЬНОЙ СРЕДЫ")
    print("=" * 60)
    
    check_python_version()
    test_basic_packages()
    test_chemprop_v2()
    test_functionality()
    check_installed_packages()
    
    print("=" * 60)
    print("🎉 ПРОВЕРКА ЗАВЕРШЕНА!")
    print("Виртуальная среда готова к работе с данными и нейросетями!")

if __name__ == "__main__":
    main()

