# Todo Backend API Documentation

## Overview
This API provides a secure, JWT-authenticated interface for managing user tasks in the Todo application. All endpoints require a valid JWT token issued by Better Auth.

## Authentication
All API endpoints require a valid JWT token in the Authorization header:
```
Authorization: Bearer <jwt_token>
```

The user_id in the JWT token must match the user_id in the URL path for all operations.

## Base URL
All endpoints are rooted at `/api/` and require authentication.

## Endpoints

### GET /{user_id}/tasks
Retrieve all tasks for the specified user.

**Headers:**
- `Authorization: Bearer <jwt_token>`

**Path Parameters:**
- `user_id` (string): User ID, must match JWT token user_id

**Query Parameters:**
- `completed` (boolean, optional): Filter by completion status

**Responses:**
- `200 OK`: Successfully retrieved tasks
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

**Responses:**
- `200 OK`: Task completion status successfully updated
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

## Error Handling
All endpoints may return these common error responses:
- `401 Unauthorized`: Missing or invalid JWT token
- `403 Forbidden`: JWT token user_id does not match URL user_id
- `404 Not Found`: Requested resource not found
- `400 Bad Request`: Invalid request parameters or body
- `422 Unprocessable Entity`: Invalid request parameters