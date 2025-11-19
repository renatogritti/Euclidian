# Euclidian Recommendation Engine

This project implements a basic recommendation engine using collaborative filtering, built with Python and FastAPI. It provides a RESTful API to get recommendations for users and items, and to find similar entities based on Euclidean distance.

## Features

-   **User-Based Collaborative Filtering**: Recommends items to a user based on the preferences of similar users.
-   **Item-Based Collaborative Filtering**: Recommends items similar to those a user has already liked.
-   **Euclidean Distance**: Used as the similarity metric between users or items.
-   **RESTful API**: Exposes recommendation functionalities via FastAPI, with automatic interactive documentation.
-   **SQLite Database**: Stores user-item interaction data.

## Architecture Overview

The application consists of three main components:

1.  **`loaddb.py`**: Responsible for loading user-item interaction data from the `euclid.db` SQLite database into in-memory data structures used by the recommendation algorithms.
2.  **`euclid.py`**: Contains the core recommendation logic, including functions to calculate Euclidean distance, find similar users/items, and generate recommendations.
3.  **`Api-Server.py`**: A FastAPI application that exposes the recommendation logic as a REST API, allowing external clients to request recommendations and similarity scores.

## Setup

To set up and run the project locally, follow these steps:

1.  **Clone the repository (if applicable):**
    ```bash
    # Assuming this is part of a larger repository
    # git clone <your-repo-url>
    # cd <your-repo-name>/Euclidian
    ```

2.  **Create a virtual environment (recommended):**
    ```bash
    python -m venv venv
    source venv/bin/activate  # On Windows: `venv\Scripts\activate`
    ```

3.  **Install dependencies:**
    ```bash
    pip install -r requirements.txt
    ```

4.  **Ensure the database exists:**
    The application expects an `euclid.db` file with user-item interaction data. This project assumes the database is already populated.

## Usage

### Running the API Server

To start the API server with live reloading (ideal for development), run:

```bash
uvicorn Api-Server:app --reload
```

The server will typically run on `http://127.0.0.1:5000`.

## API Documentation

FastAPI provides automatic interactive API documentation. Once the server is running, you can access it at:

-   **Swagger UI**: [http://127.0.0.1:5000/docs](http://127.0.0.1:5000/docs)
-   **ReDoc**: [http://127.0.0.1:5000/redoc](http://127.0.0.1:5000/redoc)

### API Endpoints

The following endpoints are available:

#### 1. Get Similar People

-   **URL**: `/similar/people/{peopleId}`
-   **Method**: `GET`
-   **Description**: Returns a list of people similar to the given `peopleId`.
-   **Example**:
    ```bash
    curl http://127.0.0.1:5000/similar/people/JohnDoe
    ```

#### 2. Get Similar Items

-   **URL**: `/similar/item/{itemId}`
-   **Method**: `GET`
-   **Description**: Returns a list of items similar to the given `itemId`.
-   **Example**:
    ```bash
    curl http://127.0.0.1:5000/similar/item/MovieA
    ```

#### 3. Get Recommendations for a Person

-   **URL**: `/recommendation/people/{peopleId}`
-   **Method**: `GET`
-   **Description**: Returns a list of recommended items for the given `peopleId`.
-   **Example**:
    ```bash
    curl http://127.0.0.1:5000/recommendation/people/JohnDoe
    ```

#### 4. Get Recommendations for an Item

-   **URL**: `/recommendation/item/{itemId}`
-   **Method**: `GET`
-   **Description**: Returns a list of recommended items based on the given `itemId`.
-   **Example**:
    ```bash
    curl http://127.0.0.1:5000/recommendation/item/MovieA
    ```

## Future Improvements

-   **Automated Testing**: Implement unit and integration tests for the core logic and API endpoints.
-   **Scalability**: For larger datasets, consider more efficient data storage and retrieval mechanisms (e.g., a dedicated database for recommendations, or pre-calculating similarities).
-   **Containerization**: Provide a `Dockerfile` and `docker-compose.yml` for easy deployment and environment setup.
-   **Configuration Management**: Use environment variables for sensitive or environment-specific configurations.
-   **Error Handling**: Implement more robust error handling and logging.
