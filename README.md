# Prompt Library API

A simple API for managing a library of prompts, built with FastAPI and SQLite.

## Project Setup

1.  **Create a virtual environment:**
    ```bash
    python3 -m venv .venv
    source .venv/bin/activate
    ```

2.  **Install dependencies:**
    ```bash
    pip install -r requirements.txt
    ```

## Running the Application

To run the API server locally, use uvicorn:

```bash
uvicorn main:app --reload
```

The API will be available at `http://127.0.0.1:8000`.

## API Documentation

Once the application is running, you can access the interactive API documentation (Swagger UI) at `http://127.0.0.1:8000/docs`.

## API Endpoints

*   `POST /prompts/`: Create a new prompt.
*   `GET /prompts/`: Retrieve a list of prompts. Can be filtered by `type`.
*   `GET /prompts/{prompt_id}`: Retrieve a specific prompt by its ID.
*   `PUT /prompts/{prompt_id}`: Update a prompt.
*   `DELETE /prompts/{prompt_id}`: Delete a prompt.

### Prompt Types

The `type` field for a prompt must be one of the following:
*   `system`
*   `session`
*   `team`
*   `task`
