# Quickstart Guide: Phase II Frontend Implementation

**Feature**: 001-frontend-implementation
**Date**: 2026-01-09

## Overview
This guide provides instructions to quickly set up and run the Phase II frontend implementation of the Todo application.

## Prerequisites
- Node.js 18.x or higher
- npm 8.x or higher (or yarn/bun)
- A running backend server with the API endpoints available

## Setup Instructions

### 1. Clone the Repository
```bash
git clone <repository-url>
cd <repository-directory>
```

### 2. Install Dependencies
```bash
cd frontend
npm install
# or
yarn install
```

### 3. Environment Configuration
Create a `.env.local` file in the frontend directory with the following variables:

```env
NEXT_PUBLIC_API_BASE_URL=<your-backend-api-base-url>
NEXTAUTH_SECRET=<your-auth-secret>  # If using NextAuth as fallback
NEXT_PUBLIC_BETTER_AUTH_URL=<your-auth-domain>
```

### 4. Run the Development Server
```bash
npm run dev
# or
yarn dev
```

The application will be available at `http://localhost:3000`

## Running Tests

### Unit Tests
```bash
npm run test
# or
yarn test
```

### End-to-End Tests
```bash
npm run test:e2e
# or
yarn test:e2e
```

## Building for Production
```bash
npm run build
# or
yarn build
```

## Running in Production Mode
```bash
npm run start
# or
yarn start
```

## Key Scripts
- `dev`: Starts the development server with hot reloading
- `build`: Creates an optimized production build
- `start`: Runs the production build
- `lint`: Checks code for linting errors
- `test`: Runs unit tests
- `test:e2e`: Runs end-to-end tests

## Project Structure
- `app/`: Contains Next.js App Router pages and layouts
- `components/`: Reusable UI components
- `lib/`: Utility functions and API client
- `public/`: Static assets
- `tests/`: Test files

## Common Issues

### API Connection Issues
- Ensure the backend server is running
- Verify the `NEXT_PUBLIC_API_BASE_URL` is correctly set in your environment variables

### Authentication Issues
- Check that Better Auth is properly configured
- Ensure JWT tokens are being handled correctly

### Styling Issues
- Verify Tailwind CSS is properly configured
- Check that the `globals.css` file is importing Tailwind directives