---
name: create-service
description: >-
  Crea servicios en ice-task-manager/src/services/ y utilidades en src/utils/
  basadas en esos servicios. Pregunta métodos y propiedades si no están en el
  contexto. Al terminar, aplica el comando create-tests. Usar cuando el usuario
  pide crear un servicio, utilidad sobre un servicio, aiService, o invoca
  create-service.
disable-model-invocation: true
---

# Crear servicio o utilidad (React — Ice Task Manager)

Skill para implementar capa de **servicios** (`src/services/`) y **utilidades** derivadas (`src/utils/`) en `ice-task-manager/`, alineado con [docs/DEV_GUIDE.md](../../../docs/DEV_GUIDE.md) y [docs/MVP_SCOPE.md](../../../docs/MVP_SCOPE.md).

## Requisitos del usuario (obligatorios)

- **si no se han incluido métodos y propiedades o no se han pasado en el contexto, pregunta por ellas**
- **utiliza al terminar de crearlo el prompt file create-tests para crear los tests del servicio**

## Cuándo preguntar (antes de escribir código)

No implementes hasta tener lo necesario. Si falta algo en el mensaje o en archivos abiertos, **pregunta** (usa AskQuestion si está disponible; si no, en texto claro).

| Tema | Qué aclarar |
|------|-------------|
| **Tipo de artefacto** | ¿Solo servicio, solo utilidad sobre servicio existente, o ambos? |
| **Nombre y ruta** | Nombre del archivo (p. ej. `aiService.ts`) en `ice-task-manager/src/services/` o `utils/` |
| **Métodos / funciones** | Nombre, parámetros, tipo de retorno, errores esperados |
| **Propiedades / config** | URLs base, cabeceras, variables `VITE_*`, timeouts |
| **Tipos** | Tipos de `src/types/` a usar o nuevos tipos a añadir |
| **Utilidad sobre servicio** | Qué función del servicio envuelve, qué transforma o valida, y si debe seguir siendo pura |

Si el usuario da un borrador o firma parcial, confirma el resto en una sola ronda de preguntas agrupadas.

## Reglas de implementación

### Servicios (`src/services/`)

- Acceso a APIs externas, `fetch`, y lectura de `import.meta.env` (p. ej. `VITE_AI_API_KEY`).
- Sin imports desde `components/` ni hooks de React.
- Tipos compartidos desde `src/types/`; no duplicar shapes.
- Sin `any`; JSON externo: `unknown` + validación o type guard; `as` solo aquí y documentado si hace falta.
- Sin `console.log`; sin secretos hardcodeados.
- Errores: lanzar errores tipados o `Error` con mensaje útil; no tragar fallos de red.
- Exportar funciones nombradas (`camelCase`) o un objeto de servicio pequeño; un archivo = un dominio (p. ej. `aiService.ts`).

### Utilidades basadas en servicios (`src/utils/`)

- **Funciones puras**: sin `fetch`, sin `localStorage`, sin efectos secundarios.
- Pueden parsear, validar, mapear o normalizar respuestas que el **servicio** devuelve; la llamada HTTP vive en el servicio.
- Reutilizar tipos de `src/types/`; constantes en `SCREAMING_SNAKE_CASE` si aplica.
- El servicio no debe importar la utilidad si eso crea acoplamiento circular; flujo: servicio → datos → utilidad en hooks.

### Referencia MVP (IA)

Si el servicio es de sugerencia ICE:

- Proveedor sugerido: Google Gemini (`gemini-2.0-flash`).
- Entrada: descripción de tarea; salida JSON: `impact`, `confidence`, `ease`, `reasoning` (ver `IceSuggestion` en DEV_GUIDE).
- Key: `import.meta.env.VITE_AI_API_KEY`.

## Flujo de trabajo

```
1. Recopilar requisitos (preguntar lo que falte)
2. Revisar src/types/ y servicios existentes
3. Implementar servicio en src/services/<nombre>.ts
4. Si aplica: implementar utilidades en src/utils/<nombre>.ts
5. npm run lint y npm run build en ice-task-manager/
6. Tests con create-tests (obligatorio al terminar el servicio)
```

### Paso 6 — Tests con `create-tests` (obligatorio)

Tras crear o actualizar el **servicio**:

1. Lee y sigue al pie de la letra [`.cursor/commands/create-tests.md`](../../commands/create-tests.md).
2. Ejecuta el equivalente a:

   ```text
   /create-tests ice-task-manager/src/services/<nombreServicio>.ts
   ```

   Si existe un test de servicio de referencia en el repo, pásalo como segundo argumento:

   ```text
   /create-tests ice-task-manager/src/services/<nombre>.ts ice-task-manager/src/services/<ejemplo>.test.ts
   ```

3. Para utilidades nuevas en `utils/` que acompañen al servicio, genera también sus tests en la misma sesión:

   ```text
   /create-tests ice-task-manager/src/utils/<nombreUtil>.ts
   ```

4. Ejecuta `npm test` en `ice-task-manager/` hasta que pasen.
5. No des por cerrada la tarea sin archivo de test del servicio y suite en verde.

## Checklist de entrega

- [ ] Métodos y propiedades acordados con el usuario (o inferidos y confirmados)
- [ ] Servicio en `src/services/` cumple reglas DEV_GUIDE
- [ ] Utilidades (si aplica) en `src/utils/`, puras y sin HTTP
- [ ] `npm run lint` y `npm run build` sin errores
- [ ] Tests del servicio creados vía flujo `create-tests`
- [ ] `npm test` pasa
- [ ] Resumen al usuario: archivos creados, API pública y comando de test usado

## Ejemplo de invocación

```text
@create-service Necesito aiService con fetchIceSuggestion(description: string): Promise<IceSuggestion>
```

Si faltan detalles (modelo Gemini, manejo sin API key, etc.), pregunta antes de implementar.
