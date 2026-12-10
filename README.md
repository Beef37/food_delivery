# Food Delivery — микросервис расчёта логистики
Учебный backend-проект: Django хранит заказы, Flask рассчитывает тарифы. Сервисы не используют общую базу данных.

## Запуск (Windows / Git Bash)
Из корня проекта:
```bash
python -m venv .venv
source .venv/Scripts/activate
python -m pip install -r flask_service/requirements.txt -r django_service/requirements.txt
```
Терминал 1 (из корня):
```bash
source .venv/Scripts/activate
cd flask_service
python app.py
```
До интеграции проверьте API в другом терминале:
```bash
curl -X POST http://127.0.0.1:5000/calculate -H 'Content-Type: application/json' -d '{"distance":10,"delivery_type":"car"}'
```
Ожидается `{"price":"400.00","currency":"RUB"}`.
Терминал 2 (из корня):
```bash
source .venv/Scripts/activate
cd django_service
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```
Откройте http://127.0.0.1:8000/ или /admin/. Три типа доставки создаются миграцией; можно добавлять типы в админке. Для нового тарифа добавьте класс и запись в TARIFFS во Flask, затем соответствующий код в Django. Остановите Flask и создайте заказ: ожидается статус ошибки; после запуска Flask используйте действие повторного расчёта в админке.

## Контракт
POST /calculate, Content-Type: application/json. Поля: distance (число или десятичная строка, больше 0 и до 1000 км), delivery_type (walking/car/express). Ответ 200: price (десятичная строка в рублях), currency (RUB). Ответ 400: error (строка); 500: error (строка). URL настраивается через CALCULATOR_URL. Django использует таймауты подключения 2 с и чтения 3 с. Цены условные: 150; 100+30×км; автомобильный тариф ×1.5. Decimal используется для денежных расчётов.

## Архитектура
```mermaid
flowchart LR
 U[Пользователь] --> D[Django :8000]
 D --> DB[(SQLite)]
 D -->|HTTP POST JSON| F[Flask :5000]
 F -->|JSON price| D
```
```mermaid
erDiagram
 DELIVERY_TYPE ||--o{ ORDER : has
 DELIVERY_TYPE { 
  int id PK
  string code UK
  string name
 }
 ORDER {
  int id PK
  string address
  decimal distance
  int delivery_type_id FK
  string status
  decimal price
  datetime created_at
 }
```
```mermaid
sequenceDiagram
 actor U as Пользователь
 participant D as Django
 participant F as Flask
 participant B as SQLite
 U->>D: Создать заказ
 D->>B: Сохранить новый заказ
 D->>F: POST /calculate
 alt Успех
 F-->>D: 200 JSON price, currency
 D->>B: Сохранить цену и статус
 else Ошибка или таймаут
 D->>B: Сохранить статус ошибки
 end
 D-->>U: Результат
```
## Тесты
Из flask_service: `python -m unittest -v`. Из django_service: `python manage.py test`.
## Ограничения
Локальный учебный проект, не production: нет авторизации публичной формы, расчёта маршрутов, платежей и каталога еды. Расстояние вводится вручную. Секретный ключ по умолчанию предназначен только для локального запуска. Автоматический расчёт вызывается формой и админкой, а не произвольным вызовом ORM. Скриншоты следует сделать после локального запуска.
