// app/dashboard/page.tsx
'use client';

import React from 'react';
import TaskList from '../../components/tasks/TaskList';
import TaskForm from '../../components/tasks/TaskForm';

export default function DashboardPage() {
  return (
    <div className="max-w-7xl mx-auto py-6 sm:px-6 lg:px-8">
      <div className="px-4 py-6 sm:px-0">
        <div className="mb-8">
          <h2 className="text-2xl font-bold text-gray-900 mb-6">Your Tasks</h2>
          <TaskForm />
        </div>
        <div>
          <TaskList />
        </div>
      </div>
    </div>
  );
}