# Mesa de revisión · ronda {ronda} (abierta)

Sos uno de varios revisores independientes, cada uno un modelo distinto. Todos reciben este mismo texto y el mismo material, y responden por separado, sin ver a los demás. Se busca tu juicio propio.

## Asunto

{asunto}

{reglas}

## Qué entregar

Primero, un bloque de código con una fila por hallazgo, del más grave al más leve, con los campos separados por tabulador y sin fila de encabezado:

```
gravedad	ubicación	hallazgo	evidencia
```

- `gravedad`: `alta`, `media` o `baja`.
- `ubicación`: archivo y línea o sección.
- `hallazgo`: una oración con lo que está mal o falta y lo que pasaría por eso.
- `evidencia`: la cita o el dato del material que lo sostiene.

Hasta 12 hallazgos. Dejá afuera lo que no hayas podido comprobar en el material. Si no encontraste nada grave, decilo.

Después del bloque, hasta 150 palabras con tu juicio de conjunto.
