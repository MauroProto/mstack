# Ejemplos de asunto y de boleta

En las boletas de abajo, los campos van separados por un tabulador real.

Dentro del expediente, cada ruta copiada queda en `material/<su nombre>`: la carpeta `auth/` queda en `material/auth/` y el archivo `plan.md` en `material/plan.md`. Nombrá los archivos así en el asunto. `ARCHIVOS.txt` trae la lista completa.

## Decidir entre opciones

`asunto.md`:

```
Hay que elegir el ORM del servicio de cobros. Es un servicio en TypeScript sobre Postgres, con unas 40 tablas y migraciones semanales. Lo mantienen dos personas.

Criterio del dueño: prefiere el SQL a la vista y no quiere generar código en cada cambio de esquema. Acepta más trabajo manual a cambio de errores de tipos en compilación.

En `material/esquema.sql` está el esquema actual y en `material/consultas/` hay tres consultas representativas.
```

`boleta.tsv`:

```
orm	drizzle,prisma,kysely	Qué ORM usar
migraciones	propias,del_orm	Quién genera las migraciones: SQL escrito a mano o la herramienta del ORM
```

## Evaluar una lista

Las opciones forman una escala, así que van con `>`. Un ítem con votos en los dos extremos va a la ronda de cierre aunque tenga mayoría.

`boleta.tsv`:

```
tdd	entra>adaptar>fuera	skills/tdd
grilling	entra>adaptar>fuera	skills/grilling
afk	entra>adaptar>fuera	skills/afk
```

En el asunto, definí cada opción. Por ejemplo: `entra` es que vale tal cual, `adaptar` es que vale una parte y `fuera` es que no aporta.

Si las candidatas traen código, decí en el asunto qué parte no copiaste al expediente (scripts, binarios, carpetas grandes) y pedí que el motivo nombre lo que cada una ejecuta, instala o baja de la red. Sin eso los revisores votan el texto de la candidata y no lo que hace.

## Revisar un plan, un diff o un documento

La primera ronda es abierta, sin boleta.

`asunto.md`:

```
Revisión de un plan de migración de sesiones a OAuth2, antes de empezar a implementarlo. El plan está en `material/plan.md` y el código actual de autenticación en `material/auth/`.

Buscamos lo que haría fallar la migración o dejaría usuarios sin poder entrar: pasos que faltan, supuestos falsos sobre el código actual y riesgos sin plan de vuelta atrás.
```

### Revisión adversarial

Sirve cuando el cambio toca datos, permisos o dinero y un error cuesta caro. El asunto le pide a cada revisor razones para no aprobar el cambio. Fija dónde buscar, qué tiene que traer cada hallazgo y que "sin hallazgos" es una respuesta válida.

`asunto.md`:

```
Revisión adversarial de un cambio antes de publicarlo. El diff está en `material/cambio.diff` y los archivos que toca, completos, en `material/src/`.

Buscá las razones más fuertes para no publicarlo todavía. Lo que solo funciona en el camino feliz cuenta como defecto.

Mirá primero lo que sale caro o cuesta detectar:
- permisos, autenticación y aislamiento entre clientes
- pérdida, corrupción o duplicación de datos, y cambios de estado que no se pueden deshacer
- reintentos, fallos a mitad de camino y operaciones que no son idempotentes
- condiciones de carrera y supuestos de orden
- valores vacíos o nulos, tiempos de espera agotados y dependencias degradadas
- migraciones y diferencias de esquema o de versión
- fallos que quedarían sin registro

Cada hallazgo responde cuatro preguntas: qué puede salir mal, por qué ese camino del código es vulnerable, qué impacto tendría y qué cambio concreto baja el riesgo. Citá archivo y líneas. Si una conclusión depende de una inferencia, decilo.

Dejá afuera el estilo, los nombres y las sospechas sin evidencia en el material. Un hallazgo fuerte vale más que varios flojos. Si el cambio se ve seguro, decilo y no traigas hallazgos.
```

La lista de dónde buscar y las cuatro preguntas son una adaptación al español de `prompts/adversarial-review.md`, de openai/codex-plugin-cc (© 2026 OpenAI, licencia Apache-2.0).

Después de comprobar los hallazgos, la boleta de la ronda siguiente lleva uno por fila:

```
h1	confirmo>dudoso>refuto	El paso 3 borra la tabla sessions antes de migrar los tokens activos (plan.md, paso 3)
h2	confirmo>dudoso>refuto	El plan supone que todos los usuarios tienen email verificado; auth/users.ts permite null
```

## Ronda de cierre

La boleta parte de `<mesa>/ronda1/boleta_disputas.tsv` y suma propuestas y preguntas.

```
afk	entra>adaptar>fuera	skills/afk
P1	acepto,cambio	De `tdd` se conserva solo el ciclo de un comportamiento público por vez; el resto se quita
P2	acepto,cambio	`grilling` y `sharpen` se unen en una sola skill
Q1	a,b,c	¿Cuántas reglas lleva la base siempre cargada? a) cinco b) ocho c) diez
```

Una propuesta con mayoría de `acepto` queda como está. Con mayoría de `cambio`, el acta lista los reemplazos que pidió cada uno. Si coinciden, aplicalos. Si no coinciden, es una decisión del usuario.
