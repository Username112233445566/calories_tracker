```markdown
# Calories Tracker 🏃‍♂️🥗

Веб-приложение для отслеживания калорий и физической активности, разработанное на Django.

## 📋 О проекте

Calories Tracker позволяет пользователям:
- Вести учет потребляемых калорий
- Отслеживать физическую активность и сожженные калории
- Ставить и отслеживать фитнес-цели
- Просматривать аналитику и графики прогресса
- Получать персонализированные рекомендации

## 🚀 Функциональность

### 🔐 Аутентификация и профиль
- Регистрация с расширенными данными (возраст, вес, рост, пол, уровень активности)
- Авторизация и выход из системы
- Редактирование профиля пользователя

### 📊 Учет данных
- **Питание**: добавление приемов пищи с указанием калорий и типа приема
- **Тренировки**: запись физической активности, длительности и сожженных калорий
- **Цели**: установка целей (похудение, поддержание, набор массы)

### 📈 Аналитика и отчеты
- Дашборд с общей статистикой за день
- Графики потребления и расхода калорий за неделю
- Визуализация распределения приемов пищи
- Анализ активности по дням

## 🛠 Технологии

- **Backend**: Django 5.2, Python 3.11
- **Frontend**: HTML, Bootstrap 5, Chart.js
- **Database**: SQLite (разработка), готова к переходу на PostgreSQL
- **Аутентификация**: Django Allauth

## 📦 Установка и запуск

### 1. Клонирование репозитория
```bash
git clone <url-репозитория>
cd Сalories_tracker
```

### 2. Создание виртуального окружения
```bash
python -m venv venv
source venv/bin/activate  # Linux/MacOS
venv\Scripts\activate     # Windows
```

### 3. Установка зависимостей
```bash
pip install -r requirements.txt
```

### 4. Настройка базы данных
```bash
python manage.py makemigrations
python manage.py migrate
```

### 5. Создание суперпользователя (опционально)
```bash
python manage.py createsuperuser
```

### 6. Загрузка демо-данных (рекомендуется)
```bash
python load_demo_data.py
```

### 7. Запуск сервера
```bash
python manage.py runserver
```

Приложение будет доступно по адресу: http://127.0.0.1:8000/

## 👤 Демо-доступ

Для тестирования можно использовать демо-аккаунт:
- **Логин**: `demo`
- **Пароль**: `demopassword123`

## 📁 Структура проекта

```
Сalories_tracker/
├── calories/                 # Основное приложение
│   ├── models.py            # Модели данных
│   ├── views.py             # Представления
│   ├── forms.py             # Формы Django
│   ├── urls.py              # Маршруты приложения
│   └── utils.py             # Вспомогательные функции
├── core/                    # Настройки проекта
│   ├── settings.py          # Конфигурация
│   └── urls.py              # Главные URL
├── templates/               # Шаблоны HTML
│   ├── base.html            # Базовый шаблон
│   └── calories/            # Шаблоны приложения
├── static/                  # Статические файлы
│   └── js/                  # JavaScript файлы
├── load_demo_data.py        # Скрипт демо-данных
└── requirements.txt         # Зависимости проекта
```

## 🎯 Основные модели данных

- **UserProfile**: расширенный профиль пользователя
- **FoodEntry**: записи о питании
- **Workout**: записи о тренировках  
- **Goal**: цели пользователя

## 🔧 API endpoints

- `GET /` - главная страница
- `GET /calories/` - дашборд
- `GET /calories/analytics/` - аналитика с графиками
- `GET /calories/profile/` - профиль пользователя
- `GET /calories/goal/` - управление целями
- `GET /calories/add_food/` - добавление питания
- `GET /calories/add_workout/` - добавление тренировки

## 📊 Расчет калорий

Приложение использует формулу Миффлина-Сан Жеора для расчета базового метаболизма (BMR):

- **Мужчины**: `BMR = 10 × вес + 6.25 × рост - 5 × возраст + 5`
- **Женщины**: `BMR = 10 × вес + 6.25 × рост - 5 × возраст - 161`

Суточная норма калорий рассчитывается с учетом уровня активности.

## 🚀 Развертывание в продакшене

Для продакшн-окружения рекомендуется:

1. Использовать PostgreSQL вместо SQLite
2. Настроить сбор статических файлов
3. Использовать WSGI сервер (Gunicorn)
4. Настроить обратный прокси (Nginx)
5. Включить DEBUG = False

## 🤝 Вклад в проект

Если вы хотите внести вклад в проект:

1. Форкните репозиторий
2. Создайте ветку для вашей функции (`git checkout -b feature/AmazingFeature`)
3. Закоммитьте изменения (`git commit -m 'Add some AmazingFeature'`)
4. Запушьте в ветку (`git push origin feature/AmazingFeature`)
5. Откройте Pull Request

## 📄 Лицензия

Этот проект распространяется под лицензией MIT. Смотрите файл `LICENSE` для подробностей.

## 👨‍💻 Автор

Разработано в рамках учебного проекта по Django.

---

⭐ Не забудьте поставить звезду, если проект вам понравился!
```

## 📋 **Дополнительные файлы которые можно создать:**

### **Файл: `LICENSE`**
```text
MIT License

Copyright (c) 2025 Calories Tracker

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```

### **Файл: `.gitignore`** (если еще нет)
```gitignore
# Django
*.log
*.pot
*.pyc
__pycache__/
local_settings.py
db.sqlite3
media/

# Virtual environment
venv/
.env

# IDE
.vscode/
.idea/
*.swp
*.swo

# OS
.DS_Store
Thumbs.db

# Database
*.db
```
