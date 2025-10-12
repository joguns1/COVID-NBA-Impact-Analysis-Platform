// Jest setup file for React Testing Library
import '@testing-library/jest-dom';

// Mock IntersectionObserver for components that might use it
global.IntersectionObserver = class IntersectionObserver {
  constructor() {}
  disconnect() {}
  observe() {}
  unobserve() {}
};

// Mock window.alert for tests
Object.defineProperty(window, 'alert', {
  writable: true,
  value: jest.fn(),
});

// Mock window.scrollTo for tests
Object.defineProperty(window, 'scrollTo', {
  writable: true,
  value: jest.fn(),
});

// Mock localStorage
const localStorageMock = {
  getItem: jest.fn(),
  setItem: jest.fn(),
  removeItem: jest.fn(),
  clear: jest.fn(),
};
global.localStorage = localStorageMock;

// Mock sessionStorage
const sessionStorageMock = {
  getItem: jest.fn(),
  setItem: jest.fn(),
  removeItem: jest.fn(),
  clear: jest.fn(),
};
global.sessionStorage = sessionStorageMock;

// Provide a small compatibility alias: many tests use screen.getByAlt
// but React Testing Library exposes getByAltText. Add a helper that
// forwards getByAlt to getByAltText when used on the screen object.
import { screen } from '@testing-library/react';
if (!screen.getByAlt && screen.getByAltText) {
  screen.getByAlt = (...args) => screen.getByAltText(...args);
}
