# Docker Guide для ChemProp проекта

## 🐳 Обзор

Этот проект контейнеризован с помощью Docker для обеспечения воспроизводимости и удобства развертывания.

## 📋 Требования

- Docker Desktop для Windows
- Docker Compose

## 🚀 Быстрый старт

### 1. Сборка образа
```bash
# Используя скрипт
.\docker_scripts\build.bat

# Или вручную
docker build -t chemprop-project:latest .
```

### 2. Запуск контейнера
```bash
# Интерактивный режим
.\docker_scripts\run.bat

# Фоновый режим
.\docker_scripts\run_detached.bat

# Или вручную
docker-compose up
```

### 3. Остановка контейнера
```bash
.\docker_scripts\stop.bat
```

## 📁 Структура проекта

```
ChemProp_project/
├── Dockerfile              # Конфигурация Docker образа
├── docker-compose.yml      # Конфигурация сервисов
├── .dockerignore           # Игнорируемые файлы
├── docker_scripts/         # Скрипты для работы с Docker
│   ├── build.bat
│   ├── run.bat
│   ├── run_detached.bat
│   ├── stop.bat
│   └── clean.bat
├── data/                   # Данные (монтируется в контейнер)
├── models/                 # Модели (монтируется в контейнер)
├── outputs/                # Результаты (монтируется в контейнер)
└── requirements.txt        # Зависимости Python
```

## 🔧 Основные команды

### Docker Compose команды:
```bash
# Запуск в фоновом режиме
docker-compose up -d

# Просмотр логов
docker-compose logs -f

# Остановка
docker-compose down

# Пересборка
docker-compose build --no-cache
```

### Docker команды:
```bash
# Запуск контейнера
docker run -it chemprop-project:latest

# Запуск с монтированием директорий
docker run -it -v ${PWD}/data:/app/data chemprop-project:latest

# Просмотр запущенных контейнеров
docker ps

# Удаление образа
docker rmi chemprop-project:latest
```

## 🌐 Порты

- **8888** - Jupyter Notebook (основной сервис)
- **8889** - Jupyter Notebook (дополнительный сервис)
- **6006** - TensorBoard (если понадобится)

## 📊 Использование

### 1. Обучение модели
```bash
# В контейнере
chemprop-train --data_path data/train.csv --dataset_type regression --save_dir models/
```

### 2. Предсказание
```bash
# В контейнере
chemprop-predict --test_path data/test.csv --checkpoint_dir models/ --preds_path outputs/predictions.csv
```

### 3. Jupyter Notebook
```bash
# Запуск Jupyter сервиса
docker-compose up jupyter

# Доступ через браузер: http://localhost:8889
```

## 🔍 Отладка

### Просмотр логов:
```bash
docker-compose logs chemprop
```

### Доступ к контейнеру:
```bash
docker-compose exec chemprop bash
```

### Проверка состояния:
```bash
docker-compose ps
```

## 🧹 Очистка

### Очистка ресурсов:
```bash
.\docker_scripts\clean.bat
```

### Полная очистка:
```bash
docker-compose down -v
docker system prune -a
```

## ⚠️ Важные замечания

1. **Данные сохраняются** - директории `data/`, `models/`, `outputs/` монтируются в контейнер
2. **Изменения кода** - исходный код также монтируется для разработки
3. **Порты** - убедитесь, что порты 8888, 8889, 6006 свободны
4. **Ресурсы** - Docker может потреблять значительные ресурсы системы

## 🎯 Преимущества Docker

- ✅ **Воспроизводимость** - одинаковое окружение везде
- ✅ **Изоляция** - не влияет на основную систему
- ✅ **Портабельность** - легко переносить между системами
- ✅ **Масштабируемость** - легко развертывать на серверах
- ✅ **Версионирование** - контроль версий окружения

## 📚 Дополнительные ресурсы

- [Docker Documentation](https://docs.docker.com/)
- [Docker Compose Documentation](https://docs.docker.com/compose/)
- [ChemProp Documentation](https://chemprop.readthedocs.io/)





