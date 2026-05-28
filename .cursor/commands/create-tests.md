# Crear tests para un archivo

Genera el archivo de tests del archivo indicado, siguiendo las convenciones del proyecto.

## Argumentos

| Posición | Placeholder | Obligatorio | Descripción |
|----------|-------------|-------------|-------------|
| 1 | `$1` | Sí | Ruta del archivo fuente al que escribir tests (p. ej. `ice-task-manager/src/utils/ice.ts`) |
| 2 | `$2` | No | Ruta de un archivo de tests existente como referencia de estilo y estructura |

**Invocación:**

```text
/create-tests $1
/create-tests $1 $2
```

Valores en esta ejecución:

- **Archivo objetivo:** `$1`
- **Ejemplo de referencia:** `$2` (si está vacío, infiere el estilo del proyecto)

Si `$1` está vacío, pide al usuario la ruta del archivo antes de continuar.

## Objetivo

Crear o completar tests que cubran el comportamiento público y los casos límite del archivo `$1`, sin duplicar lógica innecesaria ni tests triviales que solo afirmen lo obvio.

## Pasos

1. **Leer el archivo objetivo** (`$1`): exports, funciones, componentes, hooks y dependencias externas.
2. **Detectar el stack de tests** en el proyecto (`package.json`, configs existentes):
   - Si hay Vitest, Jest, o Testing Library, úsalos.
   - Si no hay framework configurado y el proyecto es Vite + React, configura **Vitest** + **@testing-library/react** de forma mínima (solo si hace falta para ejecutar los tests) y documenta los scripts en `package.json`.
3. **Si `$2` tiene valor**, léelo y replica:
   - Estructura de carpetas y nombre del archivo de test
   - Estilo de imports, `describe`/`it`/`test`, matchers y mocks
   - Nivel de granularidad y patrones de arrange-act-assert
4. **Si `$2` está vacío**, infiere convenciones del repo:
   - Colocación: `*.test.ts(x)` junto al fuente o carpeta `__tests__` según lo que ya exista
   - Idioma de descripciones: español si el resto de tests del proyecto está en español; si no, inglés
5. **Escribir los tests**:
   - Cubrir caminos felices, errores y bordes relevantes
   - Funciones puras (`utils/`): sin mocks salvo que dependan de globals
   - Componentes React: `@testing-library/react`, interacciones de usuario, accesibilidad básica
   - Hooks: `@testing-library/react` con `renderHook` si aplica
   - Servicios: mock de `fetch` o dependencias externas
6. **Ejecutar la suite** del archivo creado (p. ej. `npm test -- <patrón>`) y corregir fallos hasta que pasen.
7. **No modificar** el archivo fuente `$1` salvo que un bug impida testear; en ese caso, coméntalo al usuario.

## Criterios de calidad

- Nombres de test descriptivos (qué hace + resultado esperado).
- Tests independientes: sin orden ni estado compartido entre casos.
- Sin `console.log` ni `any` innecesarios.
- Sin tests que solo comprueben que una constante existe o que un mock devuelve lo mockeado sin lógica real.

## Salida esperada

- Ruta del archivo de tests creado o actualizado.
- Resumen breve de qué se cubre (casos principales).
- Comando usado para ejecutar los tests y resultado (pass/fail).
