# This is the python image
FROM python:3.14-slim

# Use uv for venv
COPY --from=ghcr.io/astral-sh/uv:latest /uv /uvx /bin/

# make a directory for my code
WORKDIR /app

#pull the requirements
COPY requirements.txt .

#run the requirements file
RUN uv pip install --system --no-cache -r requirements.txt 


#copy my code
COPY . .

#expose where your app will run
EXPOSE 8501

#how to run my app
CMD ["streamlit", "run", "app.py", "--server.address=0.0.0.0"]