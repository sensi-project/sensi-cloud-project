# Use a small Python container
FROM python:3.9-slim

# Make a directory for our app
WORKDIR /app

# Copy our files
COPY . .

# Install ingredients
RUN pip install --no-cache-dir -r requirements.txt

# Open the door (port)
EXPOSE 3000

# Start the app
CMD ["python", "app.py"]