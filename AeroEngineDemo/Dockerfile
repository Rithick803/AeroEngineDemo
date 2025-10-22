# Dockerfile

# Use a small Python base image
FROM python:3.10-slim

# Set the working directory inside the container
WORKDIR /app

# Copy and install dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy the application code
COPY app_simulation.py .

# Command to run the application when the container starts
CMD ["python", "app_simulation.py"]

