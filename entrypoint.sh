#!/bin/sh
set -e

if [ -n "$POSTGRES_HOST" ]; then
  echo "Waiting for Postgres at $POSTGRES_HOST:$POSTGRES_PORT..."
  until pg_isready -h "$POSTGRES_HOST" -p "${POSTGRES_PORT:-5432}" >/dev/null 2>&1; do
    sleep 1
  done
fi

echo "Running migrations..."
python backend/manage.py migrate --noinput

echo "Starting server..."
python backend/manage.py runserver 0.0.0.0:8000


