# Data Model: Phase II Backend Implementation

## Task Entity

### Fields
- **id** (UUID, Primary Key)
  - Type: UUID (string format)
  - Constraints: Unique, Not Null
  - Auto-generated using UUID4
  
- **user_id** (String)
  - Type: String
  - Constraints: Not Null, Indexed
  - Purpose: Links task to authenticated user
  
- **title** (String)
  - Type: String
  - Constraints: Not Null, Length 1-200 characters
  - Purpose: Task title/description
  
- **description** (String)
  - Type: String
  - Constraints: Optional, Max length 1000 characters
  - Purpose: Detailed task description
  
- **completed** (Boolean)
  - Type: Boolean
  - Default: False
  - Purpose: Task completion status
  
- **created_at** (DateTime)
  - Type: DateTime (ISO 8601 format)
  - Constraints: Not Null
  - Auto-generated on creation
  
- **updated_at** (DateTime)
  - Type: DateTime (ISO 8601 format)
  - Constraints: Not Null
  - Auto-generated on creation and updates

### Indexes
- Index on `user_id` for efficient user-based queries
- Index on `completed` for efficient filtering of completed/incomplete tasks

### Relationships
- Each Task belongs to exactly one User (identified by user_id)
- No direct relationships to other entities

### Validation Rules
- Title must be 1-200 characters
- Description must be 0-1000 characters
- user_id must match authenticated user's ID
- All operations must be filtered by user_id for data isolation

### State Transitions
- `completed` field can transition between True and False via PATCH /complete endpoint
- All other fields can be modified via PUT endpoint
- Task can be created (POST) and deleted (DELETE)