#!/bin/bash

echo "Setting up ChatBot ShortUrl project..."

# Tạo mạng nếu không tồn tại
if ! docker network ls | grep -q "salary_dispatcher_network"; then
    echo "Creating docker network 'salary_dispatcher_network'..."
    docker network create salary_dispatcher_network
else
    echo "Network 'salary_dispatcher_network' already exists."
fi

# Build và chạy docker containers
echo "Building and starting containers..."
docker-compose up --build -d

echo "Setup complete! The application should be running on http://localhost:8123"
echo "PostgreSQL is running on port 5444"

# Show container status
docker-compose ps 