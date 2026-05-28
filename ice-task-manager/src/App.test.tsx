import { screen } from '@testing-library/react';
import { describe, expect, it } from 'vitest';
import App from './App';
import { renderWithTheme } from './test/renderWithTheme';

describe('App', () => {
  it('muestra el título principal como encabezado de nivel 1', () => {
    renderWithTheme(<App />);

    expect(
      screen.getByRole('heading', { level: 1, name: /ice task manager/i })
    ).toBeInTheDocument();
  });

  it('muestra el subtítulo descriptivo del gestor', () => {
    renderWithTheme(<App />);

    expect(screen.getByText('Gestor de tareas con priorización ICE')).toBeInTheDocument();
  });
});
