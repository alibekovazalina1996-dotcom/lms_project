\# LMS Project



Бэкенд для LMS-системы (Django REST Framework).



\## Установка и запуск



1\. Создайте виртуальное окружение:

&#x20;  `python -m venv venv`

2\. Активируйте его.

3\. Установите зависимости:

&#x20;  `pip install -r requirements.txt`

4\. Выполните миграции:

&#x20;  `python manage.py migrate`

5\. Запустите сервер:

&#x20;  `python manage.py runserver`



Документация API доступна по адресам:

\- `http://127.0.0.1:8000/api/courses/`

\- `http://127.0.0.1:8000/api/lessons/`

## API Endpoints

- `GET/POST /api/courses/` — список и создание курсов
- `GET/PUT/PATCH/DELETE /api/courses/{id}/` — детали, обновление и удаление курса
- `GET/POST /api/lessons/` — список и создание уроков
- `GET/PUT/PATCH/DELETE /api/lessons/{id}/` — детали, обновление и удаление урока

