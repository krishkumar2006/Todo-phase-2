# Data Model: Phase II Frontend Implementation

**Feature**: 001-frontend-implementation
**Date**: 2026-01-09

## Overview
This document defines the data models for the Phase II frontend implementation of the Todo application. These models represent the entities that will be used in the frontend application and their properties.

## User Entity

Represents an authenticated user in the system.

### Properties
- `id` (string): Unique identifier for the user provided by Better Auth
- `email` (string): User's email address
- `name` (string): User's display name
- `createdAt` (Date): Timestamp when the user account was created
- `updatedAt` (Date): Timestamp when the user account was last updated
- `role` (string): User's role in the system (default: 'user')

### Validation Rules
- `email` must be a valid email format
- `name` must be 1-50 characters long
- `id` must be unique across all users

## Task Entity

Represents a task in the system that belongs to a specific user.

### Properties
- `id` (string): Unique identifier for the task
- `title` (string): Title of the task (required)
- `description` (string): Detailed description of the task (optional)
- `completed` (boolean): Whether the task is completed (default: false)
- `userId` (string): ID of the user who owns this task
- `createdAt` (Date): Timestamp when the task was created
- `updatedAt` (Date): Timestamp when the task was last updated
- `dueDate` (Date): Optional due date for the task

### Validation Rules
- `title` must be 1-100 characters long
- `description` can be up to 1000 characters long
- `completed` must be a boolean value
- `userId` must reference a valid user ID
- `dueDate` must be a valid future date if provided

## Relationships

### User to Task
- One user can have many tasks (1 to many relationship)
- Tasks are linked to users via the `userId` property
- When a user is deleted, all their tasks should also be deleted (cascading delete handled by backend)

## State Transitions

### Task State Transitions
- `active` → `completed`: When user marks task as complete
- `completed` → `active`: When user unmarks task as complete

## Data Flow

### Client-Side State Management
- User session data is managed by Better Auth
- Task data is fetched from the backend API and cached temporarily in component state
- Optimistic updates are used for immediate UI feedback during task operations
- Server state is synchronized after successful API operations