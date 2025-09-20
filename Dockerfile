# Use Python image
FROM python:3.10-slim

# Set workdir
WORKDIR /app

# Copy dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy app
COPY app.py .

# Expose port 80 inside container
EXPOSE 80

# Run the app
CMD ["python", "app.py"]

