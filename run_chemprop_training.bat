@echo off
echo 🚀 Запуск обучения модели ChemProp...
echo.

REM Создаем директорию для модели
if not exist "models\chemprop_model" mkdir "models\chemprop_model"

REM Запускаем обучение
.\venv\Scripts\chemprop.exe train ^
    --data_path data/sample_molecules.csv ^
    --dataset_type regression ^
    --save_dir models/chemprop_model ^
    --target_columns molecular_weight,logp,solubility ^
    --epochs 5 ^
    --batch_size 16 ^
    --hidden_size 300 ^
    --depth 3

echo.
echo ✅ Обучение завершено!
pause

