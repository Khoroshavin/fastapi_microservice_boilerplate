#!/bin/sh

echo "MSG_STREAM | DEVELOPMENT"

## DOCS Generation and Serving
# Kafka
#faststream docs gen app_msg_stream.app:kafka_app > asyncapi-kafka.json
#faststream docs serve app_msg_stream.app:kafka_app --port 8002 --host 0.0.0.0
#mv asyncapi-kafka.json app_msg_stream/asyncapi-kafka.json

## RabbitMQ
#faststream docs gen app_msg_stream.app:rabbit_app > asyncapi-rabbit.json
#faststream docs serve app_msg_stream.app:rabbit_app --port 8003 --host 0.0.0.0
#mv asyncapi-rabbit.json app_msg_stream/asyncapi-rabbit.json

##faststream run app_msg_stream.app:app --reload & faststream docs serve app_msg_stream.app:app --host 0.0.0.0 --port 8002
#faststream run app_msg_stream.app:app --reload


