// contexts/AuthContext.tsx
'use client';

import React, { createContext, useContext, useState, useEffect, ReactNode } from 'react';
import { User } from '../lib/types';
import { getCurrentUser, isAuthenticated } from '../lib/auth';

interface AuthContextType {
  user: User | null;
  loading: boolean;
  login: (email: string, password: string) => Promise<boolean>;
  logout: () => void;
  register: (email: string, password: string, name: string) => Promise<boolean>;
}

const AuthContext = createContext<AuthContextType | undefined>(undefined);

export function AuthProvider({ children }: { children: ReactNode }) {
  const [user, setUser] = useState<User | null>(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    // Check if user is authenticated on initial load
    const checkAuthStatus = async () => {
      if (isAuthenticated()) {
        const currentUser = getCurrentUser();
        setUser(currentUser);
      }
      setLoading(false);
    };

    checkAuthStatus();
  }, []);

  const login = async (email: string, password: string): Promise<boolean> => {
    setLoading(true);
    try {
      // In a real implementation, this would call the signin function from auth.ts
      // and update the user state accordingly
      // Placeholder implementation:
      const userData = {
        id: 'user-123',
        email,
        name: 'Test User', // In real implementation, this would come from the API
        createdAt: new Date(),
        updatedAt: new Date(),
        role: 'user'
      };
      
      setUser(userData);
      localStorage.setItem('auth-token', 'fake-jwt-token');
      localStorage.setItem('user-info', JSON.stringify(userData));
      return true;
    } catch (error) {
      console.error('Login failed:', error);
      return false;
    } finally {
      setLoading(false);
    }
  };

  const logout = () => {
    setUser(null);
    localStorage.removeItem('auth-token');
    localStorage.removeItem('user-info');
  };

  const register = async (email: string, password: string, name: string): Promise<boolean> => {
    setLoading(true);
    try {
      // In a real implementation, this would call the signup function from auth.ts
      // and update the user state accordingly
      // Placeholder implementation:
      const userData = {
        id: 'user-123',
        email,
        name,
        createdAt: new Date(),
        updatedAt: new Date(),
        role: 'user'
      };
      
      setUser(userData);
      localStorage.setItem('auth-token', 'fake-jwt-token');
      localStorage.setItem('user-info', JSON.stringify(userData));
      return true;
    } catch (error) {
      console.error('Registration failed:', error);
      return false;
    } finally {
      setLoading(false);
    }
  };

  const value = {
    user,
    loading,
    login,
    logout,
    register
  };

  return (
    <AuthContext.Provider value={value}>
      {children}
    </AuthContext.Provider>
  );
}

export function useAuth() {
  const context = useContext(AuthContext);
  if (context === undefined) {
    throw new Error('useAuth must be used within an AuthProvider');
  }
  return context;
}