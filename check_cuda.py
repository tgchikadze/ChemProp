#!/usr/bin/env python3
"""
Проверка поддержки CUDA в системе
"""

def check_cuda_support():
    """Проверяет поддержку CUDA"""
    print("🔍 ПРОВЕРКА ПОДДЕРЖКИ CUDA")
    print("=" * 50)
    
    try:
        import torch
        print(f"✅ PyTorch версия: {torch.__version__}")
        
        # Проверяем CUDA
        cuda_available = torch.cuda.is_available()
        print(f"🎯 CUDA доступна: {'✅ ДА' if cuda_available else '❌ НЕТ'}")
        
        if cuda_available:
            print(f"📦 CUDA версия: {torch.version.cuda}")
            print(f"🎮 Количество GPU: {torch.cuda.device_count()}")
            
            for i in range(torch.cuda.device_count()):
                gpu_name = torch.cuda.get_device_name(i)
                gpu_memory = torch.cuda.get_device_properties(i).total_memory / 1024**3
                print(f"   GPU {i}: {gpu_name} ({gpu_memory:.1f} GB)")
            
            # Тестируем создание тензора на GPU
            try:
                test_tensor = torch.tensor([1.0, 2.0, 3.0]).cuda()
                print("✅ Тест создания тензора на GPU: УСПЕШНО")
            except Exception as e:
                print(f"❌ Ошибка при создании тензора на GPU: {e}")
        else:
            print("💡 CUDA недоступна. Возможные причины:")
            print("   • PyTorch установлен без поддержки CUDA")
            print("   • Драйверы NVIDIA не установлены")
            print("   • CUDA toolkit не установлен")
            
    except ImportError:
        print("❌ PyTorch не установлен")
        return False
    except Exception as e:
        print(f"❌ Ошибка при проверке CUDA: {e}")
        return False
    
    return cuda_available

def check_chemprop_cuda():
    """Проверяет поддержку CUDA в ChemProp"""
    print("\n🧪 ПРОВЕРКА CHEMPROP + CUDA")
    print("=" * 50)
    
    try:
        import chemprop
        print(f"✅ ChemProp версия: {chemprop.__version__}")
        
        # Проверяем, может ли ChemProp использовать GPU
        import torch
        if torch.cuda.is_available():
            print("✅ ChemProp может использовать GPU для ускорения обучения")
            print("💡 Для использования GPU добавьте параметр: --gpu 0")
        else:
            print("⚠️ ChemProp будет работать только на CPU")
            
    except ImportError:
        print("❌ ChemProp не установлен")
    except Exception as e:
        print(f"❌ Ошибка при проверке ChemProp: {e}")

def main():
    """Основная функция"""
    cuda_available = check_cuda_support()
    check_chemprop_cuda()
    
    print("\n📊 ИТОГОВЫЙ РЕЗУЛЬТАТ:")
    print("=" * 50)
    if cuda_available:
        print("🎉 CUDA ДОСТУПНА! Можете использовать GPU для ускорения")
        print("🚀 Рекомендации:")
        print("   • Используйте --gpu 0 для обучения моделей")
        print("   • GPU значительно ускорит обучение больших моделей")
        print("   • Увеличьте batch_size для лучшего использования GPU")
    else:
        print("⚠️ CUDA недоступна, но это не критично")
        print("💡 Рекомендации:")
        print("   • ChemProp отлично работает на CPU")
        print("   • Для небольших датасетов CPU достаточно")
        print("   • При необходимости можно установить PyTorch с CUDA")

if __name__ == "__main__":
    main()

