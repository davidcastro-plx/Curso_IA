# Commit Agent — guía rápida

Propósito

- Reglas para agentes automáticos que crean commits/PRs.

Pre-commit checks (obligatorios)

- Ejecutar linters: e.g. `npm run lint` / `flake8` / `dotnet format`
- Ejecutar tests: e.g. `npm test` / `pytest`
- Ejecutar typecheck (si aplica): `mypy` / `tsc --noEmit`

Formato de commit

- Usar Conventional Commits:
  - `feat(scope): descripción breve`
  - `fix(scope): descripción breve`
  - `chore(scope): descripción breve`
- Incluir referencia a issue/pr: `... (#123)`

Branching

- Nombre: `feature/ISSUE-descripción`, `fix/ISSUE-descripción`, `chore/desc`
- Crear rama por cada cambio lógico.

CI / Merge

- No mergear hasta CI verde.
- Preferir squash/rebase para mantener historial limpio (según política del repo).

Ejemplo de flujo local (antes de commit)

- Ejecutar: `npm run lint && npm test && npm run build`
- Commit: `git add . && git commit -m "fix(auth): validar token expire (#42)"`

Errores

- Si fallan tests, abrir issue o revertir cambios y notificar mantenedor(es).
