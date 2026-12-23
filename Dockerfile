
FROM python:3.12-alpine

ARG APP_VERSION=local

ENV APP_VERSION=${APP_VERSION} \
    PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    MESA_DB=/data/mesa.sqlite3

LABEL org.opencontainers.image.revision="${APP_VERSION}"

WORKDIR /srv

RUN apk upgrade --no-cache \
    && addgroup -S -g 10001 mesa \
    && adduser -S -D -H -u 10001 -G mesa mesa \
    && mkdir -p /data \
    && chown 10001:10001 /data

COPY requirements.txt .

RUN python -m pip install \
    --no-cache-dir \
    --only-binary=:all: \
    --require-hashes \
    -r requirements.txt

COPY app/ app/

USER 10001:10001

EXPOSE 8000

CMD ["python", "-m", "app"]
