# Plan de Implementación: Gestor de Tareas ICE

**Proyecto:** MVP React + TypeScript + Material UI  
**Objetivo:** Aplicación de gestión de tareas con cálculo automático de prioridad ICE mediante IA  
**Duración estimada:** 2-3 sprints / 8 iteraciones

---

## Estructura de tareas (6-8 implementaciones)

### **TAREA 1: Setup inicial del proyecto (Vite + React + TypeScript + ESLint + Prettier)**

**Objetivos:**

- Crear proyecto Vite con React + TypeScript
- Instalar Material UI y dependencias esenciales
- Configurar ESLint + Prettier + TypeScript estricto
- Estructura base de carpetas según `react-development-checklist.md`

**Entregas:**

- `package.json` actualizado
- `tsconfig.json` con `strict: true`
- `.eslintrc.json` + `.prettierrc`
- Carpeta `src/` con estructura mínima (types, components, features, services, utils, hooks)
- `README.md` con instrucciones de ejecución

**Dependencias:**

- `react`, `react-dom`
- `@mui/material`, `@mui/icons-material`
- `typescript`, `eslint`, `prettier`

**Criterio de aceptación:**

- Proyecto arrancable con `npm install` + `npm run dev`
- No hay errores de ESLint/TypeScript
- Estructura de carpetas según especificación

---

### **TAREA 2: Theme MUI y componentes base UI**

**Objetivos:**

- Crear archivo `theme/theme.ts` con configuración de color, tipografía y espaciado
- Implementar `App.tsx` con `ThemeProvider` y layout base
- Crear componentes UI atómicos reutilizables

**Entregas:**

- `src/theme/theme.ts` (configuración centralizada)
- `src/App.tsx` (layout principal con ThemeProvider)
- Componentes en `src/components/ui/`:
  - `PrimaryButton.tsx`
  - `NumericInput.tsx` (input numérico 1-10 con validación)
  - `Loader.tsx` (CircularProgress con mensaje)
  - `ErrorAlert.tsx` (Alert de MUI para errores)
  - `SuccessSnackbar.tsx` (Snackbar de confirmación)

**Componentes MUI usados:**

- `ThemeProvider`, `createTheme`
- `Button`, `TextField`, `CircularProgress`, `Alert`, `Snackbar`

**Criterio de aceptación:**

- Componentes renderizables y tipados con TypeScript
- Theme consistente aplicado a todos los componentes
- Componentes aceptan props y callbacks correctamente

---

### **TAREA 3: Servicio de IA (`useIceEstimator` hook y API)**

**Objetivos:**

- Crear `services/iceApi.ts` con función `estimateIce()`
- Implementar hook `hooks/useIceEstimator()` para manejar llamadas a IA
- Incluir modo mock para testing sin clave API
- Validación y parseo de respuesta JSON

**Entregas:**

- `src/services/iceApi.ts`
  - Función `estimateIce(description: string): Promise<IceResult>`
  - Interfaz `IceResult { Impact: number; Confidence: number; Ease: number }`
  - Validación de valores (rango 1-10)
  - Modo mock para desarrollo
- `src/hooks/useIceEstimator.ts`
  - Hook que expone: `{ data, loading, error, estimate }`
  - Manejo de timeouts
  - Parseo de respuesta

**Notas:**

- Usar Hugging Face Inference API o similar (gratuita)
- Documentar en `README.md` cómo obtener la clave API
- Incluir modo mock por defecto para demos

**Criterio de aceptación:**

- Hook devuelve estado `{ data, loading, error }`
- Mock funciona sin conexión a internet
- Validación rechaza valores fuera de rango 1-10
- Manejo de errores clara (timeout, respuesta inválida)

---

### **TAREA 4: Componentes de features - Formulario e Input de tareas**

**Objetivos:**

- Crear `TaskForm.tsx` para entrada de descripción
- Crear `IcePreview.tsx` para mostrar/editar Impact/Confidence/Ease
- Integrar `useIceEstimator` en TaskForm

**Entregas:**

- `src/features/tasks/components/TaskForm.tsx`
  - Campo de texto para descripción (obligatorio)
  - Botón "Calcular ICE"
  - Botones "Guardar" / "Cancelar"
  - Manejo de loading y errores
- `src/features/tasks/components/IcePreview.tsx`
  - Muestra Impact, Confidence, Ease como inputs numéricos editables
  - Recalcula ICE en tiempo real (Impact × Confidence × Ease)
  - Validación de rango 1-10

**Props esperadas:**

- `TaskForm`: `onSave(description, ice)`, `onCancel()`
- `IcePreview`: `data: IceResult`, `onUpdate(updatedIce)`, `loading`

**Criterio de aceptación:**

- TaskForm muestra loader mientras se calcula ICE
- IcePreview es editable y recalcula en tiempo real
- Botón Guardar deshabilitado si falta descripción
- Errores mostrados con ErrorAlert

---

### **TAREA 5: Gestión de estado - TasksProvider y useReducer**

**Objetivos:**

- Crear `TasksProvider` con contexto global de tareas
- Implementar reducer para acciones: ADD_TASK, UPDATE_TASK, DELETE_TASK, TOGGLE_TASK
- Crear tipos y interfaces en `features/tasks/types.ts`

**Entregas:**

- `src/features/tasks/types.ts`
  - Interface `Task { id, description, ice, impact, confidence, ease, completed, createdAt }`
  - Interface `TasksState { tasks: Task[] }`
  - Action types
- `src/features/tasks/tasks.slice.ts`
  - Reducer con lógica de ADD, UPDATE, DELETE, TOGGLE
  - Selectores para filtrar/ordenar tareas
- `src/features/tasks/context/TasksProvider.tsx`
  - Contexto que expone `{ state, dispatch, helpers: { addTask, updateTask, deleteTask, toggleTask } }`
  - Sync opcional con `localStorage`

**Criterio de aceptación:**

- Provider inyectable en App
- Acciones predecibles y fáciles de testear
- Estado se mantiene al navegar entre componentes
- Persistencia opcional en `localStorage`

---

### **TAREA 6: Lista de tareas - TaskList y TaskItem**

**Objetivos:**

- Crear `TaskList.tsx` para mostrar lista de tareas con filtros y ordenación
- Crear `TaskItem.tsx` para renderizar tarea individual
- Integrar acciones de completado, edición y eliminación

**Entregas:**

- `src/features/tasks/components/TaskList.tsx`
  - Consume estado de `TasksProvider`
  - Ordena por ICE (descendente), fecha o estado
  - Filtros: pendientes / completadas / todas
  - Renderiza lista de `TaskItem`
  - Estado vacío: mensaje amigable con CTA
- `src/features/tasks/components/TaskItem.tsx`
  - Muestra: descripción, Impact/Confidence/Ease, ICE total
  - Chip/Badge con indicador de prioridad (color según ICE)
  - Acciones: checkbox completado, botón editar, botón eliminar

**Componentes MUI usados:**

- `List`, `ListItem`, `Chip`, `IconButton`, `Checkbox`

**Criterio de aceptación:**

- Lista renderiza correctamente
- Filtros y ordenación funcionan
- Acciones (completar, eliminar) actualizan estado inmediatamente
- UI responsiva y accesible

---

### **TAREA 7: Pantalla principal - Dashboard y Navbar**

**Objetivos:**

- Crear `Navbar.tsx` con logo, botón "+ Crear tarea" y filtros
- Crear `Dashboard.tsx` como pantalla principal
- Gestionar modal/drawer para crear tarea

**Entregas:**

- `src/components/layout/Navbar.tsx`
  - Logo y nombre de app
  - Botón "+ Crear tarea"
  - Controles de filtro/ordenación
- `src/features/tasks/components/Dashboard.tsx` (o `pages/Dashboard.tsx`)
  - Resumen: total de tareas, pendientes, top ICE
  - `TaskList` integrada
  - Modal/Dialog de creación de tarea (abre TaskForm + IcePreview)
- `src/index.tsx`
  - Punto de entrada con `TasksProvider` y `ThemeProvider`

**Componentes MUI usados:**

- `AppBar`, `Toolbar`, `Container`, `Dialog`, `DialogContent`, `Box`

**Criterio de aceptación:**

- Dashboard es la pantalla de bienvenida
- Botón "+ Crear tarea" abre modal con TaskForm
- Cierre del modal guarda o cancela correctamente
- Resumen de tareas actualiza en tiempo real

---

### **TAREA 8: Integración final, validación y documentación**

**Objetivos:**

- Pruebas manuales del flujo completo
- Validación de UX según `ux-flow-ice-tasks.md`
- Documentación final en README
- Configuración de modo mock por defecto

**Entregas:**

- `README.md` completo:
  - Descripción del proyecto
  - Instrucciones de instalación
  - Cómo configurar clave API (Hugging Face u otra)
  - Modo mock (por defecto)
  - Estructura de carpetas
  - Comando para ejecutar (`npm run dev`)
  - Contribución y licencia
- `SETUP.md` o `.env.example` para variables de entorno
- Tests básicos (opcional):
  - Validación de reducers
  - Parsing de respuesta IA
  - Lógica de cálculo ICE
- Validación: flujo completo usuario (crear → calcular → editar → guardar → listar → completar → eliminar)

**Criterio de aceptación:**

- Proyecto funciona con `npm install && npm run dev`
- Flujo completo de usuario sin errores
- Documentación clara para desarrolladores/estudiantes
- Modo mock activo sin necesidad de clave API
- No hay errores ESLint/TypeScript

---

## Dependencias entre tareas

```
TAREA 1 (Setup)
  ↓
TAREA 2 (Theme + UI base)
  ↓
TAREA 3 (API + Hook)    ← Paralelo con TAREA 4
  ↓
TAREA 4 (Formulario)
  ↓
TAREA 5 (Estado global)
  ↓
TAREA 6 (Lista)
  ↓
TAREA 7 (Dashboard)
  ↓
TAREA 8 (Integración final)
```

---

## Criterios de completitud del MVP

- ✅ Usuario crea tarea con descripción
- ✅ API IA calcula Impact/Confidence/Ease automáticamente
- ✅ Usuario edita valores antes de guardar
- ✅ Tareas listadas y ordenables por ICE
- ✅ Acciones: completar, eliminar, editar
- ✅ Manejo de errores y loading states
- ✅ Proyecto ejecutable con `npm run dev`
- ✅ README con instrucciones

---

## Notas finales

- **TypeScript estricto:** `strict: true` desde el inicio
- **Testing:** consideración de tests unitarios en TAREA 3, 5 y 6
- **Scalabilidad:** estructura permite añadir features sin refactorización mayor
- **Documentación:** cada componente comienza con comentario de propósito
- **Accesibilidad:** usar componentes MUI que tienen ARIA built-in

Referencia: [mvp-gestor-tareas-ice.md](mvp-gestor-tareas-ice.md) | [react-development-checklist.md](react-development-checklist.md) | [ux-flow-ice-tasks.md](ux-flow-ice-tasks.md)
