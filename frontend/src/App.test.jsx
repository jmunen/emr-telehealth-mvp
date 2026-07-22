import { render, screen } from '@testing-library/react';
import { expect, test } from 'vitest';
import App from './App';

test('renders the Imara landing heading', () => {
  render(<App />);
  expect(
    screen.getByRole('heading', { name: /imara health & wellness/i })
  ).toBeInTheDocument();
});

test('renders the MVP tagline', () => {
  render(<App />);
  expect(screen.getByText(/EMR & Telehealth MVP/i)).toBeInTheDocument();
});
