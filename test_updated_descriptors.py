#!/usr/bin/env python3
"""
Тестовый скрипт для проверки обновленного кода молекулярных дескрипторов
"""

import sys
import traceback

def test_imports():
    """Тестирует импорты RDKit"""
    print("=== ТЕСТ ИМПОРТОВ ===")
    
    try:
        import rdkit
        print(f"✅ RDKit импортирован, версия: {rdkit.__version__}")
        
        from rdkit import Chem
        print("✅ Chem импортирован")
        
        from rdkit.Chem import Descriptors, Crippen, QED
        print("✅ Основные дескрипторы импортированы")
        
        from rdkit.Chem import rdMolDescriptors as rdMD
        print("✅ rdMolDescriptors импортирован")
        
        # Проверяем новые функции (исключая rdMolStandardize)
        if hasattr(rdMD, 'CalcNumSpiroAtoms'):
            print("✅ Новые функции RDKit 2025.3.6 доступны")
        else:
            print("⚠️  Некоторые новые функции могут быть недоступны")
        
        # Убеждаемся, что rdMolStandardize не импортируется
        try:
            from rdkit.Chem import rdMolStandardize
            print("⚠️  rdMolStandardize доступен, но не используется в коде")
        except ImportError:
            print("✅ rdMolStandardize не импортируется (как и задумано)")
        
        return True
        
    except ImportError as e:
        print(f"❌ Ошибка импорта: {e}")
        return False

def test_basic_functionality():
    """Тестирует базовую функциональность"""
    print("\n=== ТЕСТ БАЗОВОЙ ФУНКЦИОНАЛЬНОСТИ ===")
    
    try:
        from molecular_descriptors import ProteinInhibitionDescriptors
        
        # Создаем экземпляр
        calculator = ProteinInhibitionDescriptors()
        print("✅ Класс ProteinInhibitionDescriptors создан")
        
        # Тестируем простую молекулу
        test_smiles = 'CCO'  # Этанол
        descriptors = calculator.calculate_descriptors(test_smiles)
        
        if descriptors is not None:
            print(f"✅ Дескрипторы вычислены для {test_smiles}")
            print(f"   Количество дескрипторов: {len(descriptors)}")
            
            # Проверяем основные дескрипторы
            key_descriptors = ['Molecular_Weight', 'LogP', 'HBD', 'HBA']
            for desc in key_descriptors:
                if desc in descriptors:
                    print(f"   {desc}: {descriptors[desc]:.2f}")
            
            return True
        else:
            print(f"❌ Не удалось вычислить дескрипторы для {test_smiles}")
            return False
            
    except Exception as e:
        print(f"❌ Ошибка: {e}")
        traceback.print_exc()
        return False

def test_new_descriptors():
    """Тестирует новые дескрипторы"""
    print("\n=== ТЕСТ НОВЫХ ДЕСКРИПТОРОВ ===")
    
    try:
        from molecular_descriptors import ProteinInhibitionDescriptors
        
        calculator = ProteinInhibitionDescriptors()
        
        # Тестируем более сложную молекулу
        test_smiles = 'c1ccc(cc1)O'  # Фенол
        descriptors = calculator.calculate_descriptors(test_smiles)
        
        if descriptors is not None:
            # Проверяем новые дескрипторы
            new_descriptors = [
                'Molecular_Flexibility',
                'Aromaticity_Ratio', 
                'Heteroatom_Density',
                'Polarity_Index',
                'Protein_Binding_Groups',
                'Molecular_Symmetry'
            ]
            
            print(f"✅ Новые дескрипторы для {test_smiles}:")
            for desc in new_descriptors:
                if desc in descriptors:
                    print(f"   {desc}: {descriptors[desc]:.3f}")
                else:
                    print(f"   ⚠️  {desc}: недоступен")
            
            return True
        else:
            print(f"❌ Не удалось вычислить новые дескрипторы")
            return False
            
    except Exception as e:
        print(f"❌ Ошибка при тестировании новых дескрипторов: {e}")
        traceback.print_exc()
        return False

def test_multiple_molecules():
    """Тестирует обработку нескольких молекул"""
    print("\n=== ТЕСТ ОБРАБОТКИ НЕСКОЛЬКИХ МОЛЕКУЛ ===")
    
    try:
        from molecular_descriptors import ProteinInhibitionDescriptors
        
        calculator = ProteinInhibitionDescriptors()
        
        # Тестовые молекулы
        test_molecules = [
            'CCO',  # Этанол
            'c1ccccc1',  # Бензол
            'c1ccc(cc1)O',  # Фенол
        ]
        
        df = calculator.smiles_to_descriptors(test_molecules)
        
        if not df.empty:
            print(f"✅ Обработано {len(df)} молекул")
            print(f"   Количество дескрипторов: {len(df.columns)-1}")
            print(f"   Столбцы: {list(df.columns)[:5]}...")  # Показываем первые 5
            
            return True
        else:
            print("❌ DataFrame пуст")
            return False
            
    except Exception as e:
        print(f"❌ Ошибка при обработке нескольких молекул: {e}")
        traceback.print_exc()
        return False

def main():
    """Основная функция тестирования"""
    print("ТЕСТИРОВАНИЕ ОБНОВЛЕННОГО КОДА МОЛЕКУЛЯРНЫХ ДЕСКРИПТОРОВ")
    print("=" * 60)
    
    tests = [
        ("Импорты", test_imports),
        ("Базовая функциональность", test_basic_functionality),
        ("Новые дескрипторы", test_new_descriptors),
        ("Множественные молекулы", test_multiple_molecules),
    ]
    
    passed = 0
    total = len(tests)
    
    for test_name, test_func in tests:
        print(f"\n🔍 Выполняется тест: {test_name}")
        try:
            if test_func():
                print(f"✅ Тест '{test_name}' пройден")
                passed += 1
            else:
                print(f"❌ Тест '{test_name}' не пройден")
        except Exception as e:
            print(f"❌ Тест '{test_name}' завершился с ошибкой: {e}")
    
    print(f"\n" + "=" * 60)
    print(f"РЕЗУЛЬТАТЫ ТЕСТИРОВАНИЯ: {passed}/{total} тестов пройдено")
    
    if passed == total:
        print("🎉 Все тесты пройдены успешно!")
        print("✅ Код готов к использованию")
    else:
        print("⚠️  Некоторые тесты не пройдены")
        print("🔧 Проверьте установку RDKit и зависимости")
    
    return passed == total

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)
