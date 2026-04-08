# AI Agent API

This project is a simple task-based AI agent service built with FastAPI and Docker.

The agent receives a task from the user and returns a response based on the type of request. For example, it can respond differently to planning, summarizing, or question-solving tasks.

## Features

- REST API built with FastAPI
- Dockerized application
- Task-based response logic
- Swagger UI support for testing

## Technologies Used

- Python
- FastAPI
- Uvicorn
- Docker

## Project Structure

- `app.py` – main application and agent logic
- `requirements.txt` – Python dependencies
- `Dockerfile` – Docker configuration

## How to Run

Build the Docker image:

```bash
docker build -t my-agent-api .
