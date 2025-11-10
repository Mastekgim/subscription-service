# 🧪 Тестирование Subscription Service API

## 📋 Список всех эндпоинтов

### ✅ Существующие (GET, POST)
- `POST /subscriptions/activate` - Активировать подписку
- `GET /subscriptions/status?user_id={user_id}` - Получить статус подписки
- `GET /subscriptions/all` - Получить все подписки
- `POST /subscriptions/cancel?user_id={user_id}` - Отменить подписку

### 🆕 Новые (PUT, PATCH, DELETE)
- `PUT /subscriptions/{user_id}` - Полное обновление подписки
- `PATCH /subscriptions/{user_id}` - Частичное обновление подписки
- `DELETE /subscriptions/{user_id}` - Удалить подписку

---

## 🚀 Запуск проекта

```bash
# 1. Запустить Docker Compose
docker-compose up --build

# 2. Открыть Swagger UI
http://localhost:8080/docs
```

---

## 📝 Примеры запросов

### 1️⃣ POST - Создать подписку

**Endpoint:** `POST /subscriptions/activate`

**Body:**
```json
{
  "user_id": "user_123",
  "plan_type": "Premium"
}
```

**Ответ:**
```json
{
  "message": "Subscription activated",
  "subscription": {
    "id": "507f1f77bcf86cd799439011",
    "user_id": "user_123",
    "plan_type": "Premium",
    "start_date": "2025-11-09T10:00:00",
    "end_date": "2026-11-09T10:00:00",
    "payment_status": "paid"
  }
}
```

---

### 2️⃣ GET - Получить статус подписки

**Endpoint:** `GET /subscriptions/status?user_id=user_123`

**Ответ:**
```json
{
  "user_id": "user_123",
  "plan_type": "Premium",
  "is_active": true,
  "start_date": "2025-11-09T10:00:00",
  "end_date": "2026-11-09T10:00:00",
  "payment_status": "paid"
}
```

---

### 3️⃣ GET - Получить все подписки

**Endpoint:** `GET /subscriptions/all`

**Ответ:**
```json
{
  "count": 2,
  "subscriptions": [
    {
      "id": "507f1f77bcf86cd799439011",
      "user_id": "user_123",
      "plan_type": "Premium",
      "start_date": "2025-11-09T10:00:00",
      "end_date": "2026-11-09T10:00:00",
      "payment_status": "paid"
    },
    {
      "id": "507f1f77bcf86cd799439012",
      "user_id": "user_456",
      "plan_type": "Basic",
      "start_date": "2025-11-09T11:00:00",
      "end_date": "2025-12-09T11:00:00",
      "payment_status": "paid"
    }
  ]
}
```

---

### 4️⃣ PUT - Полное обновление подписки

**Endpoint:** `PUT /subscriptions/user_123`

**Body:**
```json
{
  "plan_type": "Standard",
  "payment_status": "paid",
  "end_date": "2025-12-31T23:59:59"
}
```

**Ответ:**
```json
{
  "message": "Subscription updated successfully",
  "subscription": {
    "id": "507f1f77bcf86cd799439011",
    "user_id": "user_123",
    "plan_type": "Standard",
    "start_date": "2025-11-09T10:00:00",
    "end_date": "2025-12-31T23:59:59",
    "payment_status": "paid"
  }
}
```

---

### 5️⃣ PATCH - Частичное обновление подписки

**Endpoint:** `PATCH /subscriptions/user_123?plan_type=Premium&payment_status=pending`

**Ответ:**
```json
{
  "message": "Subscription partially updated",
  "subscription": {
    "id": "507f1f77bcf86cd799439011",
    "user_id": "user_123",
    "plan_type": "Premium",
    "start_date": "2025-11-09T10:00:00",
    "end_date": "2026-11-09T10:00:00",
    "payment_status": "pending"
  }
}
```

---

### 6️⃣ DELETE - Удалить подписку

**Endpoint:** `DELETE /subscriptions/user_123`

**Ответ:** `204 No Content` (пустое тело)

**Если подписка не найдена:**
```json
{
  "detail": "Subscription for user user_123 not found"
}
```

---

### 7️⃣ POST - Отменить подписку (cancel)

**Endpoint:** `POST /subscriptions/cancel?user_id=user_123`

**Ответ:**
```json
{
  "message": "Subscription cancelled",
  "user_id": "user_123"
}
```

---

## 🧪 Тестирование через cURL

```bash
# 1. Создать подписку
curl -X POST "http://localhost:8080/subscriptions/activate" \
  -H "Content-Type: application/json" \
  -d '{"user_id": "user_123", "plan_type": "Premium"}'

# 2. Получить статус
curl -X GET "http://localhost:8080/subscriptions/status?user_id=user_123"

# 3. Обновить подписку (PUT)
curl -X PUT "http://localhost:8080/subscriptions/user_123" \
  -H "Content-Type: application/json" \
  -d '{"plan_type": "Standard", "payment_status": "paid", "end_date": "2025-12-31T23:59:59"}'

# 4. Частичное обновление (PATCH)
curl -X PATCH "http://localhost:8080/subscriptions/user_123?plan_type=Basic"

# 5. Удалить подписку
curl -X DELETE "http://localhost:8080/subscriptions/user_123"
```

---

## 📊 Clean Architecture Structure

```
┌─────────────────────────────────────────┐
│   Interface Adapters (Controllers)      │
│   subscription_router.py                │
│   - GET, POST, PUT, PATCH, DELETE       │
└──────────────┬──────────────────────────┘
               │
┌──────────────▼──────────────────────────┐
│   Use Cases (Business Logic)            │
│   subscription_service.py               │
│   - activate, update, delete, cancel    │
└──────────────┬──────────────────────────┘
               │
┌──────────────▼──────────────────────────┐
│   Domain Layer (Entities & Interfaces)  │
│   - Subscription (entity)               │
│   - SubscriptionRepository (interface)  │
└──────────────┬──────────────────────────┘
               │
┌──────────────▼──────────────────────────┐
│   Infrastructure (Database)             │
│   mongo_subscription_repo.py            │
│   - MongoDB implementation              │
└─────────────────────────────────────────┘
```

---

## ✅ Что изменилось

### Новые файлы/обновления:
1. ✅ `subscription_router.py` - добавлены PUT, PATCH, DELETE эндпоинты
2. ✅ `schemas.py` - добавлены новые Pydantic модели
3. ✅ `subscription_service.py` - добавлена бизнес-логика для update/delete
4. ✅ `repositories.py` - добавлены новые методы в интерфейс
5. ✅ `mongo_subscription_repo.py` - реализованы новые методы для MongoDB

---

## 🎯 Соответствие Assignment

| Требование | Статус | Комментарий |
|-----------|--------|-------------|
| POST (Create) | ✅ | `/subscriptions/activate` |
| GET (Read) | ✅ | `/subscriptions/status`, `/subscriptions/all` |
| PUT (Update) | ✅ | `/subscriptions/{user_id}` |
| DELETE | ✅ | `/subscriptions/{user_id}` |
| Clean Architecture | ✅ | 4 слоя: Domain, Use Case, Interface, Infrastructure |
| Dependency Rule | ✅ | Зависимости направлены внутрь |
| MongoDB | ✅ | Используется MongoDB с Replica Set |
| Docker | ✅ | docker-compose с NGINX load balancer |

---

## 🐛 Troubleshooting

**Проблема:** `404 Not Found` при DELETE
- **Решение:** Убедитесь, что подписка существует. Проверьте через GET запрос.

**Проблема:** Swagger UI не открывается
- **Решение:** Проверьте, что Docker контейнеры запущены: `docker ps`

**Проблема:** MongoDB connection error
- **Решение:** Подождите ~30 секунд после запуска docker-compose для инициализации Replica Set.

---

## 📚 Дополнительно

### Проверка здоровья сервиса:
```bash
curl http://localhost:8080/healthz
```

### Просмотр логов:
```bash
docker-compose logs -f app1
docker-compose logs -f nginx
```