FROM python:3.12-slim-bullseye

# Set working directory
WORKDIR /app

# Install required packages
RUN apt-get update && apt-get install -y gcc dos2unix

# Copy requirements and install dependencies
COPY requirements.txt .
RUN python -m pip install --upgrade pip setuptools wheel
RUN pip install --no-cache-dir -r requirements.txt

# Copy application code
COPY . .

# Set PYTHONPATH so Python can find modules inside _src
ENV PYTHONPATH="/app/_src"

# Convert line endings and set permissions
RUN dos2unix start.sh && \
    chmod +x start.sh

# Expose FastAPI port
EXPOSE 8023

# Start the app
CMD ["./start.sh"]
