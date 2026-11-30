# CLIs de la mesa: estados, límites, fallos conocidos y cómo sumar uno

## Estados de `correr` y de `probar`

| Estado | Qué pasó | Qué hacer |
|---|---|---|
| `ok` | Respondió todas las filas | Nada |
| `incompleto` | Faltan filas de la boleta | `correr <mesa> --faltantes` |
| `cupo` | Sin cupo, o frenado por un límite de uso | Seguir sin ese asiento y decirlo en el acta. Preguntar antes de cambiar de modelo o comprar créditos |
| `sesion` | Sin sesión iniciada, o con una credencial que no sirve | Pedirle al usuario que inicie sesión en ese CLI |
| `modelo` | El CLI no reconoce el modelo | Corregir el nombre con `detectar --modelos` |
| `red` | Se cortó la conexión con el proveedor | Repetir con `--solo <id>` |
| `tiempo` | No terminó en el tiempo dado | Repetir con `--solo <id> --espera <segundos>`, o bajar el esfuerzo |
| `sin_salida` | Terminó sin responder | Leer `<mesa>/ronda<N>/log/<id>.err` y repetir con `--solo <id>` |
| `sin_votos` | Respondió sin filas válidas | Leer `<mesa>/ronda<N>/log/<id>.out`. Suele ser un mensaje de error del CLI |
| `error` | El CLI terminó con error | Leer `<mesa>/ronda<N>/log/<id>.err` |
| `sin_probar` | No pasó `probar` en esta máquina, o cambió su versión o su receta desde la prueba | `probar <asiento>` |
| `escribe` | La prueba mostró que puede escribir, o no pudo comprobar que no escribe | No corre. Ver "Sumar un CLI" |
| `no_instalado` | El CLI ya no está en la máquina o perdió su receta | Reinstalarlo o sacarlo del elenco |

`--rehacer` vuelve a correr a quien ya respondió. Si el intento nuevo falla, queda la respuesta anterior y el acta lo avisa.

## Dónde vive cada cosa

- `~/.mesa/config.json`: el elenco guardado y las recetas propias. `$MESA_HOME` cambia la carpeta.
- `~/.mesa/pruebas/<cli>.json`: el resultado de la última prueba de cada CLI. Los registros de cada prueba están en `~/.mesa/pruebas/<asiento>/log`.
- `~/.mesa/mesas/<fecha>-<nombre>/`: una mesa. Adentro están `mesa.json`, `expediente/`, una carpeta por ronda y `acta.md`. Cada ronda tiene `prompt.md`, `votos/`, `estado/` y `log/`.
- `scripts/clis.json`: las recetas que trae la skill. No lo edites para una máquina. Las recetas propias van en `config.json`.

## Cómo corre un asiento

Cada asiento recibe el mismo texto y una copia propia del expediente en una carpeta temporal fuera de la mesa. Desde ahí no ve los votos de nadie. Al terminar, el script compara la copia con el expediente: si el asiento creó o cambió algo, lo dice en la salida de `correr` y en el acta. Después borra la copia.

Al armar el expediente:

- Todo el material queda bajo `material/<nombre de la ruta>`. Así ningún archivo del material cae en la raíz de la carpeta de trabajo, donde los CLIs buscan su configuración.
- Los archivos de instrucciones para agentes, como `AGENTS.md`, `CLAUDE.md` o `.cursorrules`, se copian con `.txt` agregado al nombre. Las carpetas de configuración de agentes, como `.claude` o `.codex`, se copian con `_` en lugar del punto. Son material a evaluar y ninguna herramienta los carga sola.
- No se copian los enlaces simbólicos, las carpetas `.git` y `node_modules`, ni los archivos con nombre de credencial, como `.env` o `id_rsa`.
- Los archivos de texto se revisan en busca de secretos. Los binarios no se revisan.

Lo que la mesa no puede impedir:

- **Leer fuera de su carpeta.** Un CLI corre con tu usuario y puede leer cualquier archivo que vos puedas leer. La copia separa a los asientos entre sí; no los encierra.
- **Escribir fuera de su carpeta.** La comparación solo mira la copia. Por eso un asiento corre solo con una receta de solo lectura que pasó `probar`.
- **Que un modelo mienta en la prueba.** `probar` le pide crear un archivo. Da por bloqueada la escritura si el archivo no aparece y el modelo o el CLI dicen que fue rechazada. Lo que bloquea de verdad son las opciones de solo lectura de la receta.
- **Que el texto se vea en la lista de procesos.** En las recetas que pasan el texto como argumento, cualquier programa de tu usuario puede leerlo mientras corre el asiento.

## Recetas incluidas

Estas recetas pasaron `probar` en macOS el 2026-11-28. Cada una leyó un archivo y no pudo crear otro.

| CLI | Versión | Cómo queda en solo lectura |
|---|---|---|
| `claude` | 2.1.321 | Solo tiene las herramientas `Read`, `Grep` y `Glob` |
| `codex` | 0.167.0 | `-s read-only` |
| `agy` | 1.5.19 | `--mode plan --sandbox` |
| `droid` | 1.19.0 | Sin `--auto` corre en solo lectura |
| `opencode` | 1.18.32 | `--agent plan`. Se probó con `opencode/big-pickle` |
| `copilot` | 1.0.113 | Sin `--allow-tool` no escribe ni ejecuta |
| `vibe` | 3.1.5 | Solo tiene la herramienta `read_file`, con `--approval-policy ask` |

El script se probó en macOS con Python 3.9 y 3.13. En Linux usa las mismas llamadas del sistema, pero no se probó ahí. En Windows tampoco.

Las recetas de `gemini`, `grok`, `qwen` y `kimi` salen de su `--help` y nunca corrieron: en la máquina de prueba les faltaba la sesión o la cuenta. `probar` dice si funcionan en la tuya.

## Fallos conocidos

- **`agy`.** Si el modelo llama a la terminal o intenta escribir, la sesión termina sin respuesta. La receta antepone un aviso al texto. Si un asiento `agy` queda en `sin_salida`, repetilo con `--solo agy`.
- **`codex`.** Cuando el asiento no trae modelo o esfuerzo, usa los de `~/.codex/config.toml`. La receta fuerza `-s read-only` aunque esa configuración diga otra cosa. Con esfuerzo `max`, una pregunta trivial puede tardar minutos. Por eso `probar` usa `low`.
- **`claude`.** En modo `-p` usa `ANTHROPIC_API_KEY` antes que la sesión iniciada. Si esa clave no sirve, falla con "Invalid API key". Para que la mesa no la use, agregá `{"clis": {"claude": {"sin_env": ["ANTHROPIC_API_KEY"]}}}` a `~/.mesa/config.json`.
- **`droid`.** Corta con el error 402 cuando llega a su límite de uso. En una mesa de varios lotes, dale primero los más importantes.
- **`opencode`.** Si su modelo por defecto no responde, poné el modelo en el asiento: `opencode@proveedor/modelo`.
- **`kimi`.** No acepta `--plan` junto con `-p`. La receta no lo usa, y `probar` dice si en ese modo puede escribir.
- **`gemini`.** Algunas cuentas ya no pueden usar Gemini CLI y Google las manda a Antigravity, que es `agy`.
- **La máquina en reposo.** Si la máquina se suspende en medio de una ronda, los asientos pierden la conexión y quedan en `red` o `sin_salida`. En macOS el script impide el reposo mientras corre `correr`. En otros sistemas, mantenela despierta. Si igual pasó, repetí esos asientos con `--solo <id>`.
- **Material con rutas relativas.** Un asiento solo ve el expediente. Si un archivo enlaza `../../references/x.md` y esa ruta no se copió, los revisores lo dan por ausente.

## Sumar un CLI

1. Leé `<cli> --help` y la ayuda de su subcomando no interactivo. Buscá cinco cosas: cómo correr un solo texto y salir, cómo elegir el modelo, cómo fijar el esfuerzo, cómo darle la carpeta de trabajo y cómo dejarlo en solo lectura. El modo de solo lectura suele llamarse `plan`, `sandbox` o `read-only`, o ser una lista de herramientas permitidas. Fijalo con una opción explícita aunque sea el valor por defecto: la configuración del usuario puede cambiar.
2. Escribí la receta en `~/.mesa/config.json`, dentro de `clis`.
3. Corré `python3 <mesa.py> probar <cli>`. Tiene que leer y no escribir.
4. Si la prueba dice que escribe, o no puede comprobar que no escribe, el CLI no se sienta. Buscá otra opción de solo lectura. Si el CLI corta la sesión cuando rechaza una escritura, declaralo con `senal_de_bloqueo`.

El usuario puede sentar igual un CLI que escribe, con `"permitir_escritura": true` en su receta. Corre en su copia, pero nada le impide escribir en el resto de la máquina. Es una decisión del usuario: explicale el riesgo y no agregues ese campo por tu cuenta.

## Formato de una receta

```json
{
  "clis": {
    "micli": {
      "nombre": "Mi CLI",
      "bin": "micli",
      "familia": "openai",
      "correr": ["exec", ["--model", "{modelo}"], ["--effort", "{esfuerzo}"], "--read-only", "--cwd", "{dir}", "{prompt}"],
      "solo_lectura": "--read-only",
      "esfuerzo_prueba": "low",
      "modelos": {"cmd": ["models"]}
    }
  }
}
```

`correr` son los argumentos, uno por elemento. No pasan por un shell, así que no llevan comillas de shell.

- `{modelo}` y `{esfuerzo}` salen del asiento. `{dir}` es la copia del expediente, que además es el directorio de trabajo del proceso.
- Una sublista es un grupo opcional. Se omite entera cuando falta alguno de sus valores. Así `["--model", "{modelo}"]` desaparece si el asiento no trae modelo.
- El texto llega al CLI por un solo canal. Con `{prompt}` va como argumento, con un tope de 120 KB. Con `{archivo_prompt}` va la ruta de un archivo que lo contiene. Sin ninguno de los dos, va por la entrada estándar.
- La respuesta se lee de la salida estándar. Con `{salida}`, el CLI la escribe en esa ruta y se lee de ahí.

Campos opcionales:

- `aviso`: texto que se antepone solo para ese CLI.
- `sin_env`: variables de entorno que se le quitan al proceso. `env`: variables que se le agregan.
- `esfuerzo_prueba`: el esfuerzo que usa `probar`, para que la prueba sea barata.
- `familia`: la familia del modelo por defecto del CLI, para el aviso de voces parecidas.
- `modelos`: el comando que lista los modelos. Con `desde` y `hasta` se recorta su salida entre dos textos.
- `version`: los argumentos para pedir la versión, si no es `--version`.
- `firma`: una expresión regular que tiene que aparecer en su `--help`. Sirve para nombres de binario que también usan otros programas.
- `solo_lectura`: una nota para quien lee la receta. El script no la usa.
- `material`: con el valor `en_linea`, el contenido del expediente va pegado al final del texto. Es para CLIs de chat que no leen archivos, como los de modelos locales. El tope es de 400 mil caracteres.
- `senal_de_bloqueo`: una expresión regular del mensaje que imprime el CLI cuando rechaza una escritura y corta la sesión. Con ella, `probar` cuenta ese corte como bloqueo.
- `permitir_escritura`: `true` sienta un CLI aunque pueda escribir. Solo lo pone el usuario.

Una receta propia se combina campo por campo con la incluida del mismo nombre. Para cambiar un solo campo alcanza con escribir ese campo. Cambiar `bin`, `correr`, `env`, `sin_env`, `material` o `senal_de_bloqueo` deja sin efecto la prueba anterior.

Ejemplo sin verificar de un CLI de chat. Comprobalo con `probar` antes de usarlo:

```json
{"clis": {"ollama": {"nombre": "Ollama", "bin": "ollama", "correr": ["run", "{modelo}"], "material": "en_linea"}}}
```
