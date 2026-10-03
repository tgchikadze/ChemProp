#!/usr/bin/env python3
"""
Тестовый скрипт для проверки установленных библиотек
"""

def test_imports():
    """Тестирует импорт всех основных библиотек"""
    print("Проверка установленных библиотек...")
    
    try:
        import pandas as pd
        print(f"✓ pandas {pd.__version__}")
    except ImportError as e:
        print(f"✗ pandas: {e}")
    
    try:
        import numpy as np
        print(f"✓ numpy {np.__version__}")
    except ImportError as e:
        print(f"✗ numpy: {e}")
    
    try:
        import torch
        print(f"✓ torch {torch.__version__}")
    except ImportError as e:
        print(f"✗ torch: {e}")
    
    try:
        import torchvision
        print(f"✓ torchvision {torchvision.__version__}")
    except ImportError as e:
        print(f"✗ torchvision: {e}")
    
    try:
        import torchaudio
        print(f"✓ torchaudio {torchaudio.__version__}")
    except ImportError as e:
        print(f"✗ torchaudio: {e}")
    
    try:
        import sklearn
        print(f"✓ scikit-learn {sklearn.__version__}")
    except ImportError as e:
        print(f"✗ scikit-learn: {e}")
    
    try:
        import matplotlib
        print(f"✓ matplotlib {matplotlib.__version__}")
    except ImportError as e:
        print(f"✗ matplotlib: {e}")
    
    try:
        import seaborn as sns
        print(f"✓ seaborn {sns.__version__}")
    except ImportError as e:
        print(f"✗ seaborn: {e}")
    
    try:
        import scipy
        print(f"✓ scipy {scipy.__version__}")
    except ImportError as e:
        print(f"✗ scipy: {e}")

def test_basic_functionality():
    """Тестирует базовую функциональность"""
    print("\nТестирование базовой функциональности...")
    
    try:
        import pandas as pd
        import numpy as np
        
        # Создаем простой DataFrame
        df = pd.DataFrame({
            'A': np.random.randn(5),
            'B': np.random.randn(5)
        })
        print("✓ Создание DataFrame с pandas и numpy")
        
        # Тестируем PyTorch
        import torch
        x = torch.randn(3, 4)
        print("✓ Создание тензора PyTorch")
        
        # Тестируем matplotlib
        import matplotlib.pyplot as plt
        plt.figure(figsize=(6, 4))
        plt.plot([1, 2, 3, 4], [1, 4, 2, 3])
        plt.title("Тест matplotlib")
        plt.savefig("test_plot.png")
        plt.close()
        print("✓ Создание графика matplotlib")
        
        print("\n🎉 Все основные библиотеки работают корректно!")
        
    except Exception as e:
        print(f"✗ Ошибка при тестировании: {e}")

if __name__ == "__main__":
    test_imports()
    test_basic_functionality()

