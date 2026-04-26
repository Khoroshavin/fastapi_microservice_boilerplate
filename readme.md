# FastAPI microservice boilerplate

---

## Architecture of the project

#### The project is written in kinda domain-driven modular architecture.

#### The project is divided into separate applications:
- API (FastAPI)
- Admin (Django)
- Worker (Celery)
  - worker
  - beat
- Msg stream (Faststream)
  - RabbitMQ
  - Kafka


#### Domains contain routers (API endpoints), API services (business operations exposed to routers), and domain services (core business logic).

#### Modules provide reusable functionality (e.g., emails, sms, notifications, payments) shared across domains.

#### A core layer handles cross-cutting concerns like settings, orm, caching, exceptions etc...

---


## Tech stack

![python](https://img.shields.io/badge/Python-3.13.12-4584b6?style=for-the-badge&logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-0.136-009485?style=for-the-badge&logo=FastAPI&logoColor=white)
![Django](https://img.shields.io/badge/Django-6.0.4-0C4B33?style=for-the-badge&logo=Django&logoColor=white)
![Celery](https://img.shields.io/badge/Celery-5.6-348613?style=for-the-badge&logo=celery&logoColor=white)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-18.0-316192?style=for-the-badge&logo=postgresql&logoColor=white)
![Redis](https://img.shields.io/badge/Redis-8.6.2-DC382D?style=for-the-badge&logo=redis&logoColor=white)
![RabbitMQ](https://img.shields.io/badge/RabbitMQ-4.1.2-FF6600?style=for-the-badge&logo=rabbitmq&logoColor=white)
![Kafka](https://img.shields.io/badge/Kafka-4.2.0-231F20?style=for-the-badge&logo=apachekafka&logoColor=white)


## Taskfile
[Documentation](https://taskfile.dev)

```shell
task
```

## Quick start
1) setup env
   - rename .env.example to .env
   - **or** export env variables from your infisical
     - (set up vars in ops/taskfiles/Evironment.yml)
    ```shell
      task export
    ```
2) Run server in docker
```sh
task up
```

## API Documentation

- Swagger UI - <http://0.0.0.0/api/swagger/>
- ReDoc - <http://0.0.0.0/api/redoc/>
- schema.json - <http://0.0.0.0/api/schema/>


## Async API documentation
- RabbitMQ - http://0.0.0.0:8002/
- Kafka - http://0.0.0.0:8003/


## Admin panel
<http://0.0.0.0:8001>

```sh
task superuser # create admin
task collect # collect static
task makemigrations-django # create migrations
task migrate-django # apply migrations
```

### Tests
```sh
task test
```

### Linters & formatter

```sh
task lint
task format
```

# Feature list

### Admin
- ✅ Django admin + Unfold in a separate container


### Database
- ✅ Postgres
- ✅ Sqlalchemy
- ✅ Pgbouncer
- ✅ Redis


### Cache
- ✅ service
- providers: 
  - ✅ Redis


### Middlewares
- ✅ Rate limiting
- ✅ Custom error handlers
- ✅ Logging
- ✅ Locale


### Email module
- providers: 
  - ✅ SMTP (fastapi-mail)
  - ✅ Sendgrid SDK
  - ️✅ Mailersend


### Sms module
- providers:
  - ✅ Twilio
  - ✅ Mailersend


### I18N
- ✅ FastAPI
- ✅ Django


### SSO
[Documentation](./src/domains/auth/services/sso/oauth.md)
- ✅️ Google


### Background tasks
- ✅ Celery Worker
- ✅ Celery Beat


### Async communications
- ✅ RabbitMQ
- ✅ Kafka


### Monitoring
- ✅️ Grafana
- ✅️ VMetrics
- ✅️ Promtail
- ️✅️ Loki
- ✅ Sentry
- ️✅ Prometheus

#### To turn on monitoring services uncomment variable COMPOSE_FILE_MONITORING in Taskfile.yml


### CI
- ✅ Github Actions
  - build image
  - push image to private registry


