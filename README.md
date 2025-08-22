# Kafka Edu Module 4

## Технические инструкции

### Инструкции по запуску решения через Docker Compose.
```bash 
docker compose up -d
```

### Назначение каждого компонента и их взаимосвязи.
services:
  x-kafka-common:
  postgres: (данные вставляются в базу на старте из файла init.sql)
  kafka-0:
  kafka-1:
  kafka-2:
  schema-registry:
  ui:
  kafka-connect:
  prometheus:
  grafana:
  debezium-ui:

### Настройки Debezium Connector.
```bash
# Проверка что kafka-connect работает:
curl -s localhost:8083
# Ожидаемый вывод вида:
{"version":"7.7.1-ccs","commit":"91d86f33092378c89731b4a9cf1ce5db831a2b07","kafka_cluster_id":"practicum"}

# Проверка подключенных плагинов, убедиться, что присутствует io.debezium.connector.postgresql.PostgresConnector
curl localhost:8083/connector-plugins 

# Настройка и регистрация коннектора:
cd kafka-connect
curl -X PUT -H 'Content-Type: application/json' --data @connector.json http://localhost:8083/connectors/pg-connector/config

# Статус коннектора и задач
curl -s http://localhost:8083/connectors/pg-connector/status

# Список топиков:
docker compose exec kafka-0 kafka-topics.sh --bootstrap-server kafka-0:9092 --list
# Ожидаемые:
#   customers.public.users
#   customers.public.orders
#   connect-config-storage, connect-offset-storage, connect-status-storage (служебные)
```

### Вставка новых данных в Postgres
```bash
docker exec -it postgres psql -U postgres-user -d customers -c \
  "INSERT INTO users (name, email) VALUES ('Eve Adams','eve@example.com');"
```

### Проверка с помошью python consumer
```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -r consumer/requirements.txt
python consumer/consumer.py
```

### Проверка метрик prometheus
```bash
curl -s http://localhost:9090/metrics | head -n 50
```

### Проверка дашборда графана
```bash
Grafana: http://localhost:3000 (admin/admin)
```

### Остановка сервисов 
```bash 
docker compose down                                
```
