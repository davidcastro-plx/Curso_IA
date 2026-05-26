# UX Design: Flujo de usuario para Gestor de Tareas ICE

Este documento describe el flujo de usuario desde que entra a la app hasta que confirma una tarea con valor ICE sugerido por IA. Incluye la jerarquía de pantallas, los componentes principales y diagramas de navegación.

---

## 1. Flujo de creación de tarea (proceso)

### Descripción general

1. El usuario abre la aplicación y aterriza en el Dashboard principal.
2. Visualiza el resumen de tareas, los filtros y el botón para crear una nueva tarea.
3. Al pulsar `+ Crear tarea`, se abre la pantalla de creación.
4. El usuario escribe la descripción y solicita el cálculo ICE.
5. La app llama a la IA y muestra un estado de carga.
6. Aparecen los valores sugeridos de Impact, Confidence y Ease.
7. El usuario puede ajustar cualquiera de los valores manualmente.
8. El ICE total se recalcula dinámicamente.
9. El usuario confirma la tarea.
10. La tarea se añade a la lista principal y vuelve al Dashboard.

### Diagrama de flujo del proceso de crear tareas

```text
[Inicio: Dashboard] --> [Acción: + Crear tarea]
      --> [Pantalla: Formulario de tarea]
            --> [Entrada: Descripción]
            --> [Botón: Calcular ICE]
                  --> [IA: Solicitar valores Impact/Confidence/Ease]
                  --> [Estado: Cargando...]
                  --> [Resultado: Mostrar valores sugeridos]
                        --> [Edición opcional de los valores]
                        --> [Cálculo: ICE = I × C × E]
                              --> [Botón: Confirmar tarea]
                                    --> [Guardar tarea]
                                          --> [Retorno: Dashboard / Lista de tareas]
```

### Puntos de interacción UX importantes

- `Calcular ICE` debe ser claramente visible y desactivar el envío hasta que haya descripción.
- Mostrar estados de `loading`, `error` y `success` con componentes MUI (`CircularProgress`, `Alert`, `Snackbar`).
- La vista previa de los valores ICE debe ser editable sin abandonar la pantalla.
- Al confirmar, la app debe mostrar un pequeño toast de éxito y regresar al listado.

---

## 2. Flujo de navegación del usuario

### Jerarquía de pantallas

- `Dashboard` (pantalla principal)
  - Resumen de tareas
  - Filtros y ordenación
  - Acceso rápido a `+ Crear tarea`
- `Task Creation / Edit` (pantalla de creación/edición)
  - Formulario con descripción
  - Botón de cálculo IA
  - Vista de `IcePreview`
- `Task Confirmation` (modal o paso interno)
  - Campos de Impact/Confidence/Ease
  - Score ICE en tiempo real
  - Confirmar / cancelar
- `Task List` (subpantalla o sección dentro de Dashboard)
  - Lista de tareas ordenadas
  - Estado y acciones para cada tarea

### Diagrama de navegación del usuario

```text
[Dashboard]
   ├─> [Task Details / Task List]
   ├─> [Button: + Crear tarea]
   │        └─> [Task Creation]
   │                 ├─> [Calcular ICE]
   │                 │      └─> [Priority Preview / PriorityModal]
   │                 └─> [Confirmar Tarea]
   └─> [Filtros / Orden]
```

### Flujo de navegación recomendado

- `Dashboard` es el hub principal.
- `Navbar` mantiene la marca y acceso a los filtros globales.
- `TaskList` es la vista central cuando hay tareas existentes.
- El proceso de creación se puede resolver en una sola pantalla con un modal de confirmación (`PriorityModal`) para ajustar ICE.

---

## 3. Jerarquía de componentes principales

### Pantallas y componentes principales

- `Navbar`
  - Logo + nombre de la app.
  - Botón `+ Crear tarea`.
  - Controles de filtro/ordenación de tareas.
  - Opcional: botón de ayuda / instrucciones.

- `Dashboard`
  - Resumen de estado (tareas totales, pendientes, top ICE).
  - `TaskList` con lista de tarjetas.
  - Estado vacío: mensaje amigable y CTA para crear tarea.

- `TaskList`
  - Contenedor de `TaskCard`.
  - Puede incluir encabezados de tabla o sección.
  - Soporta ordenación por ICE / fecha / estado.

- `TaskCard`
  - Muestra descripción, estado, score ICE.
  - Datos clave: Impact, Confidence, Ease.
  - Acciones: `Completar`, `Editar`, `Eliminar`.
  - Indicador visual de prioridad (chip MUI o badge).

- `TaskForm`
  - Input de texto para la descripción.
  - Botón `Calcular ICE`.
  - Área de `IcePreview`.
  - Botón `Guardar` / `Cancelar`.

- `IcePreview`
  - Presenta los valores sugeridos por la IA.
  - Controles numéricos MUI (`TextField type=number` o `Slider`) para Impact, Confidence, Ease.
  - Cálculo visible de `ICE = Impact × Confidence × Ease`.
  - Mensaje de validación si los valores están fuera de rango.

- `PriorityModal`
  - Modal de confirmación opcional antes de guardar.
  - Resume descripción y valores ICE.
  - Permite ajustes finales o confirmación.
  - Botones `Confirmar` / `Volver`.

- `Snackbar / Alert`
  - Feedback de éxito, error o warnings.

### Componentes MUI recomendados

- `AppBar`, `Toolbar`, `Typography`, `Button`, `IconButton`
- `Container`, `Paper`, `Grid`, `Box`
- `TextField`, `Slider`, `Chip`, `List`, `ListItem`
- `Dialog`, `DialogTitle`, `DialogContent`, `DialogActions`
- `CircularProgress`, `Snackbar`, `Alert`

---

## 4. Imagen de pantallas (MUI-based)

La siguiente imagen muestra las pantallas clave y su aspecto basado en controles Material UI.

![Wireframe de pantallas MUI](ux-wireframe.png)

Archivo generado: `ux-wireframe.png`

---

## 5. Notas de diseño visual

- El diseño debe sentirse ligero y ordenado, con espacios consistentes y botones claros.
- Usar la paleta primaria de Material UI para acciones principales y chips de prioridad.
- Priorizar la legibilidad de la lista de tareas y la accesibilidad del formulario.
- La experiencia de cálculo ICE debe ser directa: acción -> carga -> resultados -> confirmación.

---

## 6. Recomendación final

Mantener la app con un único flujo principal en el que el usuario puede crear tareas rápidamente y ajustar las puntuaciones ICE sin abandonar el contexto. La pantalla `Dashboard` debe dar control inmediato a la `TaskList`, mientras que la creación de tarea utiliza una interfaz escalonada con `PriorityModal` para confirmar los valores sugeridos.
