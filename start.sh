#!/bin/bash

#Cập nhật migration vào database nếu có
#echo "Running Alembic migrations..."
#alembic upgrade head

echo "Starting app..."
# exec uvicorn app.main:app --host 0.0.0.0 --port 8000 --ssl-keyfile ssl/private.pem --ssl-certfile ssl/fullchain.pem
exec uvicorn main:app --host 0.0.0.0 --port 8023
