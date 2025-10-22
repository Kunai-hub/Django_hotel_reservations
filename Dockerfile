FROM python:3.11-slim

ARG ENVIRONMENT="production"

ENV TZ=Europe/Moscow

RUN ln -snf /usr/share/zoneinfo/$TZ /etc/localtime && echo $TZ > /etc/timezone

RUN apt-get update \
    && apt-get install --no-install-recommends -y \
    python3-dev \
    libpq-dev \
    build-essential \
    curl \
    git \
    && apt-get autoremove -y && apt-get clean -y && rm -rf /var/lib/apt/lists/* \
    && pip install "poetry==2.2.1"

WORKDIR /code

COPY . .

RUN poetry config virtualenvs.create false \
    && poetry install --no-interaction --no-ansi

CMD ["bash", "-c", "python manage.py migrate && python manage.py runserver 0.0.0.0:8000"]
