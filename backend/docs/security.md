# Security Measures

## Authentication
- All API endpoints require a valid JWT token in the Authorization header
- Tokens are verified using the BETTER_AUTH_SECRET
- User identity is extracted from the JWT payload

## Authorization
- Each request validates that the user_id in the JWT token matches the user_id in the URL path
- Users can only access, modify, or delete their own tasks
- Access attempts to other users' resources result in 403 Forbidden responses

## Input Validation
- Task titles must be between 1-200 characters
- Task descriptions must be no more than 1000 characters
- Validation occurs before database operations

## Error Handling
- Generic error messages to prevent information disclosure
- Proper HTTP status codes (401, 403, 404, etc.) without revealing internal details

## Data Protection
- User data is isolated by user_id in all database queries
- No direct access to other users' data is possible through the API

## Best Practices
- Secrets are loaded from environment variables
- SQL injection prevention through SQLModel parameterized queries
- No sensitive data stored in logs