# Hotel Booking Service — API Документация
Простой JSON HTTP API для управления номерами отеля и их бронированиями.
Реализовано на Django + Django REST Framework.

### Общая информация:
- База данных: PostgreSQL (по умолчанию).
- Формат данных: JSON (принимает и возвращает JSON).
- Авторизация: не требуется.
- Порт по умолчанию: 8080.
- Все ошибки возвращаются в виде:
- {"error": "<описание_ошибки>"}.

### Rooms (номера отеля)
#### 1. Создание номера

```POST /api/v1/rooms/create/```

Добавляет новый номер отеля.

Параметры (Body):
- description: string
- price_per_night: integer

Пример запроса:
```shell
    curl -X POST http://127.0.0.1:8001/api/v1/rooms/create/ \
    -H "Content-Type: application/json" \
    -d '{"description": "Комфортный двухместный номер", "price_per_night": 1200.50}'
```
Успешный ответ:
```json
{
    "room_id": 1
}
```
Ошибка:
```json
{
    "error": {
        "description": [
            "This field is required."
        ]
    }
}
```
#### 2. Удаление номера

```DELETE /api/v1/rooms/delete/```

Удаляет номер и все связанные с ним бронирования.

Параметры (Body):
- room_id: integer

Пример запроса:
```shell
    curl -X DELETE -d "room_id=1" http://127.0.0.1:8001/api/v1/rooms/delete/
```
Успешный ответ:
```json
{
    "result": "Room 1 deleted"
}
```
Ошибка:
```json
{
    "error": "Room with id 3 not found"
}
```
#### 3. Список номеров

```GET /api/v1/rooms/```

Возвращает список всех номеров.
Поддерживает сортировку по цене или дате создания.

Параметры (Query):
- sort_by: string (price/created) По умолчанию - created
- order: string (asc/desc) По умолчанию - asc

Пример запроса:
```shell
    curl -X GET http://127.0.0.1:8001/api/v1/rooms/?sort_by=price&order=desc
```
Успешный ответ:
```json
[
    {
        "id": 2,
        "description": "Комфортный двухместный номер",
        "price_per_night": "1200.50",
        "created_at": "2025-10-07T17:20:56.402203+03:00"
    },
    {
        "id": 3,
        "description": "description_1",
        "price_per_night": "123.00",
        "created_at": "2025-10-07T17:27:27.944157+03:00"
    }
]
```
### Bookings (бронирования)
#### 4. Создание брони

```POST /api/v1/booking/create/```

Создаёт новую бронь для номера.

Параметры (Body):
- room_id: integer
- date_start: string (YYYY-MM-DD)
- end_date: string (YYYY-MM-DD)

Пример запроса:
```shell
      curl -X POST \
      -H "Content-Type: application/json" \
      -d '{"room_id": 2, "start_date": "2025-10-01", "end_date": "2025-10-10"}' http://127.0.0.1:8001/api/v1/booking/create/
```

Успешный ответ:
```json
{
    "booking_id": 2
}
```

Ошибки:
```json
{
    "error": "Room with id 4 is already booked for this dates"
}
```
```json
{
    "error": "Room ID is required"
}
```
```json
{
    "error": {
        "non_field_errors": [
            "Start date must be before end date"
        ]
    }
}
```
#### 5. Удаление брони

```DELETE /api/v1/booking/delete/```

Удаляет существующую бронь.

Параметры (Query):
- booking_id: string

Пример запроса:
```shell
    curl -X DELETE -d "booking_id=2" http://127.0.0.1:8001/api/v1/booking/delete/
```
Успешный ответ:
```json
{
    "result": "Booking 2 deleted"
}
```
Ошибки:
```json
{
    "error": "Booking with id 2 not found"
}
```
```json
{
    "error": "Booking ID is required"
}
```
#### 6. Список броней номера

```GET /api/v1/booking/?room_id=4```

Возвращает список всех броней для конкретного номера, отсортированных по дате начала.

Параметры (Query):
- room_id: integer

Пример запроса:
```shell
      curl -X GET "http://127.0.0.1:8001/api/v1/booking/?room_id=2"
```
Успешный ответ:
```json
[
    {
        "booking_id": 1,
        "start_date": "2025-10-01",
        "end_date": "2025-10-10"
    },
    {
        "booking_id": 3,
        "start_date": "2025-11-10",
        "end_date": "2025-11-14"
    }
]
```
Ошибки:
```json
{
    "error": "Room with id 1 not found"
}
```
```json
{
    "error": "Room ID is required"
}
```
### Коды ответов
- 200	Успешный ответ
- 201	Объект создан
- 400	Ошибка валидации или параметров
- 404	Объект не найден
- 500	Внутренняя ошибка сервер

### Пример docker-compose запуска
```shell
    docker-compose up --build
```
Сервис будет доступен на ```http://localhost:8080/api/v1/```
