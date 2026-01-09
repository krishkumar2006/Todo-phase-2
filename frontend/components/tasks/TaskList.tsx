// components/tasks/TaskList.tsx
'use client';

import React, { useState, useEffect } from 'react';
import { Task } from '../../lib/types';
import TaskItem from './TaskItem';
import { apiClient } from '../../lib/api';

export default function TaskList() {
  const [tasks, setTasks] = useState<Task[]>([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    fetchTasks();
  }, []);

  const fetchTasks = async () => {
    try {
      setLoading(true);
      const response = await apiClient.getTasks();
      
      if (response.success && response.data) {
        setTasks(response.data.tasks || []);
      } else {
        setError(response.error?.message || 'Failed to fetch tasks');
      }
    } catch (err) {
      setError(err instanceof Error ? err.message : 'Unknown error occurred');
    } finally {
      setLoading(false);
    }
  };

  const handleDelete = async (id: string) => {
    const response = await apiClient.deleteTask(id);
    
    if (response.success) {
      setTasks(tasks.filter(task => task.id !== id));
    } else {
      alert(`Failed to delete task: ${response.error?.message}`);
    }
  };

  const handleToggleComplete = async (id: string, completed: boolean) => {
    const response = await apiClient.toggleTaskCompletion(id, !completed);
    
    if (response.success && response.data) {
      setTasks(tasks.map(task => 
        task.id === id ? { ...task, completed: !completed } : task
      ));
    } else {
      alert(`Failed to update task: ${response.error?.message}`);
    }
  };

  if (loading) {
    return (
      <div className="flex justify-center items-center py-8">
        <div className="animate-spin rounded-full h-8 w-8 border-b-2 border-blue-500"></div>
        <span className="ml-2">Loading tasks...</span>
      </div>
    );
  }

  if (error) {
    return (
      <div className="bg-red-100 border border-red-400 text-red-700 px-4 py-3 rounded relative" role="alert">
        <strong className="font-bold">Error: </strong>
        <span className="block sm:inline">{error}</span>
      </div>
    );
  }

  if (tasks.length === 0) {
    return (
      <div className="text-center py-8">
        <p className="text-gray-500">No tasks yet. Create your first task!</p>
      </div>
    );
  }

  return (
    <div className="space-y-4">
      {tasks.map((task) => (
        <TaskItem 
          key={task.id} 
          task={task} 
          onDelete={handleDelete}
          onToggleComplete={handleToggleComplete}
        />
      ))}
    </div>
  );
}