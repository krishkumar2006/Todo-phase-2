# Todo Frontend Application

This is the frontend for the Todo application, built with Next.js 16+, TypeScript, and Tailwind CSS. It provides a user interface for managing tasks with authentication and authorization.

## Features

- User authentication (sign up and sign in)
- Task management (create, read, update, delete, mark complete)
- Responsive design for mobile and desktop
- JWT-based authentication
- Optimistic UI updates

## Tech Stack

- Next.js 16+ with App Router
- TypeScript
- Tailwind CSS
- Better Auth for authentication
- React Server Components and Client Components

## Getting Started

### Prerequisites

- Node.js 18.x or higher
- npm 8.x or higher (or yarn/bun)

### Installation

1. Clone the repository:
   ```bash
   git clone <repository-url>
   cd <repository-directory>
   ```

2. Navigate to the frontend directory and install dependencies:
   ```bash
   cd frontend
   npm install
   # or
   yarn install
   ```

3. Create a `.env.local` file in the frontend directory with the following variables:
   ```env
   NEXT_PUBLIC_API_BASE_URL=<your-backend-api-base-url>
   NEXTAUTH_SECRET=<your-auth-secret>
   NEXT_PUBLIC_BETTER_AUTH_URL=<your-auth-domain>
   ```

4. Run the development server:
   ```bash
   npm run dev
   # or
   yarn dev
   ```

The application will be available at `http://localhost:3000`.

## Project Structure

```
frontend/
├── app/                 # Next.js App Router pages
│   ├── (auth)/          # Authentication pages (grouped)
│   │   ├── login/page.tsx
│   │   ├── signup/page.tsx
│   │   └── layout.tsx
│   ├── dashboard/       # Protected task management pages
│   │   ├── page.tsx
│   │   ├── layout.tsx
│   │   └── tasks/
│   │       ├── page.tsx
│   │       └── [id]/page.tsx
│   ├── layout.tsx       # Root layout
│   ├── page.tsx         # Home page
│   └── globals.css      # Global styles
├── components/          # Reusable UI components
│   ├── ui/              # Base UI components (buttons, inputs, etc.)
│   ├── auth/            # Authentication-related components
│   ├── tasks/           # Task management components
│   └── common/          # Shared components (headers, footers, etc.)
├── lib/                 # Utility functions and API client
│   ├── api.ts           # Centralized API client with JWT handling
│   ├── auth.ts          # Better Auth integration
│   └── types.ts         # TypeScript type definitions
├── public/              # Static assets
└── tests/               # Test files
    ├── unit/
    ├── integration/
    └── e2e/
```

## Available Scripts

- `dev`: Starts the development server with hot reloading
- `build`: Creates an optimized production build
- `start`: Runs the production build
- `lint`: Checks code for linting errors

## API Endpoints Used

The frontend communicates with the backend API at the configured base URL. The following endpoints are used:

### Authentication Endpoints
- `POST /auth/signup` - Create a new user account
- `POST /auth/signin` - Authenticate an existing user
- `POST /auth/signout` - Sign out the current user

### Task Management Endpoints
- `GET /tasks` - Retrieve all tasks for the authenticated user
- `POST /tasks` - Create a new task for the authenticated user
- `GET /tasks/{id}` - Retrieve a specific task by ID
- `PUT /tasks/{id}` - Update an existing task
- `PATCH /tasks/{id}/complete` - Toggle the completion status of a task
- `DELETE /tasks/{id}` - Delete a specific task

## Error Handling

The application implements centralized error handling with user-friendly feedback. API errors are caught and displayed appropriately, with special handling for 401 (unauthorized) responses that trigger automatic redirects to the login page.

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.