# Alcance funcional — MVP: Gestor de Tareas Inteligente (ICE)

## Resumen

Aplicación React (sin backend) para gestionar tareas simples (ToDo) con cálculo automático del puntaje ICE (Impact, Confidence, Ease) a partir de la descripción mediante una API de IA gratuita.

**Objetivo:** proyecto de curso de React, de desarrollo simple, demostrativo y fácil de implementar.

## Requisitos funcionales esenciales

- Interfaz React de una sola página (SPA).
- Añadir tarea mediante un formulario con campo de descripción obligatorio.
- Cálculo automático del ICE al crear la tarea usando una API de IA gratuita.
- Mostrar las 3 subpuntuaciones: Impact, Confidence y Ease (valores enteros 1–10).
- Mostrar el score ICE (fórmula propuesta: ICE = Impact × Confidence × Ease) y permitir ordenamiento local por ICE.
- Permitir al usuario editar manualmente los valores sugeridos por la IA antes de guardar.
- Lista de tareas en memoria (estado React); permitir marcar completadas y eliminar tareas.
- Feedback de carga/errores durante la llamada a la API de IA.

## Flujo de usuario (casos de uso)

- Usuario escribe descripción y pulsa "Calcular ICE" o "Añadir tarea".
- App llama a la API de IA con el prompt y recibe Impact, Confidence, Ease.
- La UI muestra las puntuaciones sugeridas y el ICE calculado; el usuario confirma o ajusta y guarda la tarea.
- Tarea aparece en la lista con su ICE; usuario puede ordenar por ICE, fecha o estado, marcar como completada o borrar.

## Reglas de negocio y restricciones

- Valores de Impact/Confidence/Ease: enteros entre 1 y 10.
- ICE se calcula como producto: ICE = Impact × Confidence × Ease (se usa para ordenar y priorizar).
- Llamada a IA debe devolver un JSON claro; la app validará y recortará valores fuera de rango.

## API de IA (recomendación y ejemplo)

- Recomendado: Hugging Face Inference API (tiene plan gratuito tras registro) o cualquier endpoint de generación de texto con clave gratuita.
- La app usará `fetch` desde el cliente para invocar la API (requiere una clave si el servicio la exige). Instruir al estudiante a generar su clave en el proveedor elegido.

Prompt sugerido (plantilla):

"Dada la siguiente descripción de tarea, responde exclusivamente un JSON con tres campos: Impact, Confidence, Ease. Cada campo debe ser un entero entre 1 y 10. No incluyas texto adicional fuera del JSON.\n\nDescripción: \"<DESCRIPCION_TAREA>\"\n\nEjemplo de salida: {\"Impact\":8,\"Confidence\":7,\"Ease\":6}"

Ejemplo de petición (Hugging Face Inference API):

```javascript
const response = await fetch(
  "https://api-inference.huggingface.co/models/<modelo>",
  {
    method: "POST",
    headers: {
      Authorization: "Bearer YOUR_HF_TOKEN",
      "Content-Type": "application/json",
    },
    body: JSON.stringify({ inputs: prompt }),
  },
);
const text = await response.text();
// parsear text para extraer JSON con Impact/Confidence/Ease
```

Notas:

- Indicar en el README del curso cómo obtener la clave del proveedor (Hugging Face u otra).
- Para evitar bloqueos CORS o exposición de claves en producción, dejar claro que este MVP es sólo para entorno local y educativo.

## Diseño técnico mínimo (stack y estructura)

- Tooling: Vite + React (o Create React App si el curso ya lo usa), JavaScript o TypeScript según preferencia del curso.
- Dependencias mínimas: React, opcional: Tailwind o CSS sencillo.

Estructura de componentes mínima:

- `App` — estado raíz y layout.
- `TaskForm` — campo descripción, botón "Calcular ICE" y botones "Guardar/Cancelar".
- `IcePreview` — muestra Impact/Confidence/Ease, explicación corta y score ICE; permite editar los 3 valores.
- `TaskList` — lista de `TaskItem`.
- `TaskItem` — muestra descripción, ICE y acciones (completar, borrar, editar).

Estado y almacenamiento:

- Estado en memoria con React (`useState`/`useReducer`).
- Opcional: guardar copia local en `localStorage` sólo como ayuda para demos (documentarlo), pero marcarlo como "no persistencia real".

## UI/UX mínimos

- Formulario simple y accesible.
- Indicador de carga mientras la IA responde.
- Mensaje de error claro si la API falla o la respuesta no cumple el formato.
- Botón para ordenar por ICE (descendente) y filtro para "pendientes/completadas".

## Exclusiones (no incluye)

- Backend.
- Autenticación de usuarios.
- Persistencia real (BD remota); solo estado en memoria o `localStorage` opcional para demo.
- Paginación.
- Modo multiusuario.
- Tags o categorías avanzadas.

## Criterios de aceptación (qué debe funcionar para considerar el MVP completo)

- El usuario puede crear tareas con descripción y obtener valores ICE automáticos desde la IA.
- El usuario puede editar las subpuntuaciones antes de guardar.
- Las tareas aparecen en la lista y se pueden ordenar por ICE.
- Manejo básico de errores y UX (loader, errores legibles).
- Proyecto arrancable con comandos estándar (`npm install` / `npm run dev`) y guía en README.

## Recomendaciones para la implementación en el curso

- Usar Vite para rapidez: `npm create vite@latest my-todo -- --template react`.
- Implementar la integración IA en un hook (`useIceEstimator`) que haga la llamada y devuelva { data, loading, error }.
- Mantener el prompt y el parsing de la respuesta en un archivo separado (`services/iceApi.js`) para facilitar pruebas.
- Proveer un modo "mock" (respuesta simulada) para que los estudiantes puedan continuar sin clave de API.

## Archivo entregable

- Documento: `mvp-gestor-tareas-ice.md` (este archivo) — alcance funcional y notas para el desarrollo del MVP.

---

Si quieres, puedo también:

- Generar la plantilla base del proyecto Vite + React con los componentes mínimos.
- Añadir el hook `useIceEstimator` y un ejemplo mock para que funcione sin clave.
- Escribir el README con pasos de ejecución.

Indica cuál de esas opciones quieres que haga a continuación.
