# API Contract: Task Management API

## Base URL
All endpoints are rooted at `/api/` and require authentication.

## Authentication
All endpoints require a valid JWT token in the Authorization header:
```
Authorization: Bearer <jwt_token>
```

The user_id in the JWT token must match the user_id in the URL path for all operations.

## Common Error Responses
All endpoints may return these common error responses:
- `401 Unauthorized`: Missing or invalid JWT token
- `403 Forbidden`: JWT token user_id does not match URL user_id
- `422 Unprocessable Entity`: Invalid request parameters

## Endpoints

### GET /{user_id}/tasks
Retrieve all tasks for the specified user.

**Headers:**
- `Authorization: Bearer <jwt_token>`

**Path Parameters:**
- `user_id` (string): User ID, must match JWT token user_id

**Query Parameters:**
- `completed` (boolean, optional): Filter by completion status
- `limit` (integer, optional): Maximum number of results to return
- `offset` (integer, optional): Number of results to skip

**Responses:**
- `200 OK`: Successfully retrieved tasks
  ```json
  {
    "tasks": [
      {
        "id": "uuid-string",
        "user_id": "user-id-string",
        "title": "Task title",
        "description": "Task description",
        "completed": false,
        "created_at": "2023-01-01T00:00:00Z",
        "updated_at": "2023-01-01T00:00:00Z"
      }
    ],
    "total": 1
  }
  ```
- `401 Unauthorized`: Invalid or missing JWT token
- `403 Forbidden`: JWT token user_id does not match URL user_id

### POST /{user_id}/tasks
Create a new task for the specified user.

**Headers:**
- `Authorization: Bearer <jwt_token>`

**Path Parameters:**
- `user_id` (string): User ID, must match JWT token user_id

**Request Body:**
```json
{
  "title": "Task title (required, 1-200 chars)",
  "description": "Task description (optional, max 1000 chars)",
  "completed": false
}
```

**Responses:**
- `201 Created`: Task successfully created
  ```json
  {
    "id": "uuid-string",
    "user_id": "user-id-string",
    "title": "Task title",
    "description": "Task description",
    "completed": false,
    "created_at": "2023-01-01T00:00:00Z",
    "updated_at": "2023-01-01T00:00:00Z"
  }
  ```
- `400 Bad Request`: Invalid request body
- `401 Unauthorized`: Invalid or missing JWT token
- `403 Forbidden`: JWT token user_id does not match URL user_id

### GET /{user_id}/tasks/{id}
Retrieve a specific task by ID.

**Headers:**
- `Authorization: Bearer <jwt_token>`

**Path Parameters:**
- `user_id` (string): User ID, must match JWT token user_id
- `id` (string): Task ID

**Responses:**
- `200 OK`: Task successfully retrieved
  ```json
  {
    "id": "uuid-string",
    "user_id": "user-id-string",
    "title": "Task title",
    "description": "Task description",
    "completed": false,
    "created_at": "2023-01-01T00:00:00Z",
    "updated_at": "2023-01-01T00:00:00Z"
  }
  ```
- `401 Unauthorized`: Invalid or missing JWT token
- `403 Forbidden`: JWT token user_id does not match URL user_id
- `404 Not Found`: Task with specified ID not found

### PUT /{user_id}/tasks/{id}
Update an entire task.

**Headers:**
- `Authorization: Bearer <jwt_token>`

**Path Parameters:**
- `user_id` (string): User ID, must match JWT token user_id
- `id` (string): Task ID

**Request Body:**
```json
{
  "title": "Updated task title (required, 1-200 chars)",
  "description": "Updated task description (optional, max 1000 chars)",
  "completed": true
}
```

**Responses:**
- `200 OK`: Task successfully updated
  ```json
  {
    "id": "uuid-string",
    "user_id": "user-id-string",
    "title": "Updated task title",
    "description": "Updated task description",
    "completed": true,
    "created_at": "2023-01-01T00:00:00Z",
    "updated_at": "2023-01-02T00:00:00Z"
  }
  ```
- `400 Bad Request`: Invalid request body
- `401 Unauthorized`: Invalid or missing JWT token
- `403 Forbidden`: JWT token user_id does not match URL user_id
- `404 Not Found`: Task with specified ID not found

### PATCH /{user_id}/tasks/{id}/complete
Toggle the completion status of a task.

**Headers:**
- `Authorization: Bearer <jwt_token>`

**Path Parameters:**
- `user_id` (string): User ID, must match JWT token user_id
- `id` (string): Task ID

**Request Body:**
```json
{
  "completed": true
}
```

**Responses:**
- `200 OK`: Task completion status successfully updated
  ```json
  {
    "id": "uuid-string",
    "user_id": "user-id-string",
    "title": "Task title",
    "description": "Task description",
    "completed": true,
    "created_at": "2023-01-01T00:00:00Z",
    "updated_at": "2023-01-02T00:00:00Z"
  }
  ```
- `401 Unauthorized`: Invalid or missing JWT token
- `403 Forbidden`: JWT token user_id does not match URL user_id
- `404 Not Found`: Task with specified ID not found

### DELETE /{user_id}/tasks/{id}
Delete a specific task.

**Headers:**
- `Authorization: Bearer <jwt_token>`

**Path Parameters:**
- `user_id` (string): User ID, must match JWT token user_id
- `id` (string): Task ID

**Responses:**
- `204 No Content`: Task successfully deleted
- `401 Unauthorized`: Invalid or missing JWT token
- `403 Forbidden`: JWT token user_id does not match URL user_id
- `404 Not Found`: Task with specified ID not found