# Guía de control para desarrollo React + TypeScript (Clean Code, Material UI)

Este documento es una guía práctica y concisa para desarrollar la aplicación React del curso siguiendo principios de Clean Code, reglas de estilo estandarizadas y un diseño basado en Material (Material UI). Está pensada para minimizar la cantidad de dependencias externas y facilitar la enseñanza.

---

## Propósito

- Definir convenciones y estructura para que el equipo/studiantes implementen un MVP consistente y mantenible.
- Priorizar claridad, separación de responsabilidades y pocas librerías externas.

---

## Dependencias recomendadas (mínimas)

- `react`, `react-dom`, `typescript`.
- `@mui/material`, `@mui/icons-material`, `@mui/styles` (MUI v5).
- `eslint` + `@typescript-eslint/parser` + `@typescript-eslint/eslint-plugin` + `eslint-plugin-react` + `eslint-config-prettier`.
- `prettier` para formateo consistente.
- Opcional para desarrollo: `vite` como bundler/dev server.

Evitar añadir gestores de estado externos (Redux, MobX) para este MVP. Usar las herramientas integradas de React (useReducer + Context) y añadir una librería ligera (p. ej. Zustand) sólo si el proyecto escala.

---

## Normas de estilo (principales)

- TypeScript estricto: `strict` activado en `tsconfig.json`.
- Preferir exports nombrados (`export const`) sobre `export default` salvo componentes de entrada muy concretos.
- Componentes por archivo: un componente React por archivo.
- Nombrado de archivos: `PascalCase` para componentes (`TaskForm.tsx`), `camelCase` para utilidades (`parseIce.ts`), `index.ts` para barriles donde aplique.
- Interfaces/types en carpeta `types` o junto al módulo si son específicos.
- No usar `any`. Si es imprescindible, documentar el motivo y encapsularlo.
- Mantener funciones puras y componentes con responsabilidad única.
- Prop drilling limitado: preferir Context para estado global sencillo.
- CSS: usar el sistema de MUI (`sx`, `styled`) o CSS Modules; evitar añadir frameworks CSS adicionales.

ESLint + Prettier configurados para aplicar estas reglas automáticamente en pre-commit (opcional: `husky` + `lint-staged`).

---

## Estructura de carpetas recomendada

- `src/`
  - `index.tsx` (punto de entrada)
  - `App.tsx` (layout y Providers)
  - `types/` (tipos/DTOs globales)
  - `components/` (componentes atómicos y reutilizables)
    - `ui/` (botones, inputs, íconos wrappers)
    - `layout/` (Header, Footer, PageContainer)
  - `features/` (dominio por características)
    - `tasks/`
      - `components/` (TaskForm, IcePreview, TaskList, TaskItem)
      - `hooks/` (useTasks, useIceEstimator)
      - `services/` (iceApi.ts)
      - `types.ts`
      - `tasks.slice.ts` (si se usa useReducer pattern)
  - `hooks/` (hooks compartidos: useDebounce, useLocalStorage)
  - `services/` (API wrappers, abstracciones de fetch)
  - `utils/` (helpers puros)
  - `theme/` (theme.ts, palette, overrides)
  - `styles/` (global styles si aplica)
  - `tests/` (tests unitarios)

Razonamiento: separar por **features** facilita escalado y pruebas; `components/ui` almacena átomos reutilizables.

---

## División en componentes (sugerida)

- `App` — Proveedores (ThemeProvider, TasksProvider), ruteo mínimo si aplica.
- `TaskForm` — control de descripción, botones `Calcular ICE`, `Guardar`, `Cancelar`.
- `IcePreview` — presentación de Impact/Confidence/Ease y el ICE calculado; inputs numéricos (1–10) editables.
- `TaskList` — contenedor de lista con ordenación y filtros.
- `TaskItem` — elemento único con acciones (completar, editar, borrar).
- `Ui` (atomic): `PrimaryButton`, `NumericInput`, `Loader`, `ErrorAlert`, `IconButtonSmall`.

Patrón: dividir componentes en `presentational` (UI puro) y `container` (lógica y estado). Mantener los primeros sin side-effects.

---

## Gestión del estado

Priorizar soluciones sin librerías externas:

1. Local component state: `useState` para controles locales (p. ej. formulario no guardado).
2. Para la lista de tareas y acciones sobre ella: `useReducer` + `React.Context`.
   - Ventaja: predictable updates, fácil testing.
   - Implementación: crear `TasksProvider` que expone `state` y `dispatch` o helpers (addTask, updateTask, removeTask).
3. Persistencia opcional: `useEffect` para sincronizar con `localStorage` (serializar estado); encapsular en `hooks/useLocalStorageState`.
4. Para llamadas a la IA: custom hook `useIceEstimator(prompt)` que expone `{ data, loading, error, estimate(prompt) }`.
   - Separar parsing/validación de respuesta en `services/iceApi.ts`.

Reglas prácticas de estado:

- Mantener el estado mínimo necesario; calcular valores derivados en selectores o con `useMemo()`.
- Preferir acciones descriptivas en `useReducer` (`{ type: 'ADD_TASK', payload }`).
- Evitar lógica de negocio compleja en componentes; mover a reducers o servicios.

---

## Integración con Material UI

- Envolver la app con `ThemeProvider` y configurar `createTheme` en `theme/theme.ts`.
- Usar componentes de MUI para accesibilidad y consistencia (`TextField`, `Button`, `List`, `ListItem`, `IconButton`, `Snackbar`).
- Preferir `sx` para ajustes rápidos y `styled()` para componentes con mayor complejidad.
- Evitar estilos inline dispersos: centralizar tokens en `theme`.
- Usar la tipografía, espaciado y paleta del tema para consistencia.

---

## API de IA y Manejo de llamadas

- Crear `services/iceApi.ts` con una función `estimateIce(description: string): Promise<IceResult>`.
- `useIceEstimator` debe manejar `loading`, `error`, y timeouts.
- Validación: comprobar que cada campo devuelto sea entero entre 1 y 10; si no, recortar a rango y marcar warning en logs.
- Modo `mock`: exportar una implementación alternativa para tests y demos.

Seguridad/CORS: documentar en README que llamadas desde el cliente pueden requerir clave y exponerla; para producción usar backend.

---

## Clean Code y buenas prácticas concretas

- Nombres expresivos: `calculateIce`, `parseIceResponse`, `isValidIceValue`.
- Funciones pequeñas (< 20 líneas) y una sola responsabilidad.
- Tipos en TS para todas las firmas públicas y datos del estado.
- Tests básicos para: reducer de tareas, parsing de respuesta IA, `useIceEstimator` (mocked fetch).
- Manejo de errores centralizado: `ErrorBoundary` y mensajes locales (`Snackbar`).
- Documentar contratos de la API de IA en `services/iceApi.md` (ejemplo de prompt y respuesta esperada).

---

## Reglas de commit y revisión (sencillas)

- Mensajes de commit claros: `feat(tasks): add ICE calculation hook`.
- Pull requests: descripción concisa, capture de pantalla si hay UI.
- Revisiones: comprobar tipos, cumplir ESLint/Prettier, revisar cambios en `theme`.

---

## Archivo fuente de referencia

Basado en el alcance original: [mvp-gestor-tareas-ice.md](mvp-gestor-tareas-ice.md).

Nota sobre duplicados: he revisado los archivos `.md` y diagramas presentes en el workspace; no se detectaron entradas duplicadas que requirieran eliminación en el archivo funcional original.

---

## Pasos siguientes sugeridos (opcionales)

- Generar plantilla Vite + React + TS mínima con la estructura anterior.
- Añadir `useIceEstimator` y un mock de la API.
- Crear componentes base `TaskForm`, `IcePreview`, `TaskList`.

Si quieres, implemento cualquiera de estos pasos ahora.
