# Yatube API

## Описание

Yatube API — REST API для социальной сети, в которой пользователи публикуют
записи, комментируют их, объединяются в сообщества и подписываются друг на
друга. Проект реализует backend-часть: модели, сериализаторы, вьюсеты и
маршруты, аутентификацию по JWT-токенам, права доступа, пагинацию и поиск.

API позволяет:

- создавать, читать, редактировать и удалять публикации;
- комментировать публикации;
- просматривать сообщества;
- подписываться на других пользователей и искать подписки;
- получать, обновлять и проверять JWT-токены.

Документация API доступна в ReDoc по адресу `/redoc/` после запуска проекта.

## Стек

- Python 3.14
- Django 5.2
- Django REST Framework
- Djoser + djangorestframework-simplejwt (JWT-аутентификация)
- SQLite

## Установка

1. Клонируйте репозиторий и перейдите в его директорию:

    ```bash
    git clone <url_репозитория>
    cd api-final-yatube-new
    ```

2. Создайте и активируйте виртуальное окружение:

    ```bash
    python -m venv venv
    # Windows
    venv\Scripts\activate
    # Linux/macOS
    source venv/bin/activate
    ```

3. Установите зависимости:

    ```bash
    pip install -r requirements.txt
    ```

4. Выполните миграции:

    ```bash
    python manage.py migrate
    ```

5. Создайте суперпользователя (по желанию, для доступа в админку):

    ```bash
    python manage.py createsuperuser
    ```

6. Запустите сервер:

    ```bash
    python manage.py runserver
    ```

API будет доступно по адресу `http://127.0.0.1:8000/api/v1/`,
документация — по адресу `http://127.0.0.1:8000/redoc/`.

## Примеры запросов (Postman)
Для защищённых запросов нужен JWT-токен. Сначала получите его, затем
добавляйте заголовок `Authorization: Bearer <access_token>`.

### 1. Получить список публикаций

- **Method:** `GET`
- **URL:** `http://127.0.0.1:8000/api/v1/posts/`
- **Headers:** не требуются

### 2. Получить JWT-токен

- **Method:** `POST`
- **URL:** `http://127.0.0.1:8000/api/v1/jwt/create/`
- **Headers:** не требуются
- **Body → raw → JSON:**

```json
{
    "username": "user1",
    "password": "password"
}
```
В ответе придут access и refresh. Значение access используйте
в заголовке Authorization для защищённых запросов.

### 3. Создать публикацию

- **Method:** POST
- **URL:** `http://127.0.0.1:8000/api/v1/posts/`
- **Headers:**
  - `Authorization: Bearer <access_token>`
- **Body → raw → JSON:**

```json
{
    "text": "Моя первая публикация"
}
```

### 4. Обновить публикацию

- **Method:** PATCH
- **URL:** `http://127.0.0.1:8000/api/v1/posts/1/`
- **Headers:**
  - `Authorization: Bearer <access_token>`
- **Body → raw → JSON:**

```json
{
    "text": "Обновлённый текст"
}
```

### 5. Удалить публикацию

- **Method:** DELETE
- **URL:** `http://127.0.0.1:8000/api/v1/posts/1/`
- **Headers:** 
  - `Authorization: Bearer <access_token>`

### 6. Получить комментарии к публикации

- **Method:** GET
- **URL:** `http://127.0.0.1:8000/api/v1/posts/1/comments/`
- **Headers:** не требуются

### 7. Добавить комментарий

- **Method:** POST
- **URL:** `http://127.0.0.1:8000/api/v1/posts/1/comments/`
- **Headers:**
  - `Authorization: Bearer <access_token>`
- **Body → raw → JSON:**

```json
{
    "text": "Мой комментарий"
}
```

### 8. Получить список сообществ

- **Method:** GET
- **URL:** `http://127.0.0.1:8000/api/v1/groups/`
- **Headers:** не требуются

### 9. Подписаться на пользователя

- **Method:** POST
- **URL:** `http://127.0.0.1:8000/api/v1/follow/`
- **Headers:**
  - `Authorization: Bearer <access_token>`
- **Body → raw → JSON:**

```json
{
    "following": "user2"
}
```

### 10. Получить свои подписки

- **Method:** GET
- **URL:** `http://127.0.0.1:8000/api/v1/follow/`
- **Headers:** 
  - `Authorization: Bearer <access_token>`

### 11. Поиск по подпискам

- **Method:** GET
- **URL:** `http://127.0.0.1:8000/api/v1/follow/?search=user2`
- **Headers:** 
  - `Authorization: Bearer <access_token>`

### 12. Обновить JWT-токен

- **Method:** POST
- **URL:** `http://127.0.0.1:8000/api/v1/jwt/refresh/`
- **Headers:** не требуются
- **Body → raw → JSON:**

```json
{
    "refresh": "<refresh_token>"
}
```

### 13. Проверить JWT-токен

- **Method:** POST
- **URL:** `http://127.0.0.1:8000/api/v1/jwt/verify/`
- **Headers:** не требуются
- **Body → raw → JSON:**

```json
{
    "token": "<access_token>"
}
```