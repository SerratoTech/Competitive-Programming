# Competitive Programming

Repositorio personal de soluciones de programación competitiva, estructuras de datos y algoritmos. Cada juez o concurso tiene su carpeta en la raíz: `LeetCode/`, `CODEFORCES/`, `UVa/`, `SPOJ/`, `omegaUp/`, `Project-Euler-Solutions/` y otras. Un problema suele vivir en su propia carpeta, con una o más versiones de la solución y, a veces, casos de prueba en `in/` y `out/`.

Este archivo es el contexto inicial al abrir el repo clonado en un IDE o editor con AI. Las reglas de `## LeetCode` aplican solo a LeetCode, y solo cuando se piden. `## Commits de configuración` aplica a cambios del repo que no son la solución de un problema. En las demás carpetas, sigue el patrón que ya existe y no lo cambies salvo que se pida.

## LeetCode

### Identificar el problema

Acepta el archivo abierto, el ID, el título o el link. Con un link o un ID, consulta el título y los tags oficiales de LeetCode. No renombres problemas viejos con otro patrón, salvo que te lo pidan para ese problema.

### Crear

`Crea la carpeta y archivo inicial para el problema de LeetCode: {link, ID o título}`

- Carpeta: `LeetCode/{id}-{slug}/`
- Archivo inicial: `{id}-{slug}-v1.py`
- El slug es el título oficial en minúsculas, con palabras unidas por `-`. El separador entre el ID y el slug es `-`.
- Python 3. Stub con `class Solution`, el método del problema y un `main` mínimo.

### Versiones y formato

Al añadir o renombrar una versión:

`{id}-{slug}-v1_BFS.py`

`{id}-{slug}-v3_OPTIMAL_UNION_FIND.py`

- Versión: `-v1`, `-v2`, `-v3`, `-v3-2`, `-v4`, `-v4-1`, `-v4-2`, `-v4-3`, `-v5`. La base es `-v{n}` y la variante es `-v{n}-{k}`.
- Algoritmo al final, en mayúsculas, unido con `_`: `_BFS`, `_DFS`, `_UNION_FIND`. El sufijo nombra el algoritmo, la estructura de datos, la técnica o la heurística usada.
- `_OPTIMAL_` marca una sola versión, y solo si su código implementa esa solución. Solo se asigna cuando hay más de una (`v1`, `v2`, `v3-2`, …). Va después de la versión y antes de los tags: `-v3_OPTIMAL_UNION_FIND`, `-v3-2_OPTIMAL_DFS`.
- Con una sola versión y sin algoritmo definido, el archivo se queda en `-v1.py`. No lleva `_OPTIMAL_`.

Antes de actualizar `LeetCode/README.md`, revisa `git diff --cached --name-only`. Solo considera las implementaciones que ya están con `git add`: son las que se van a comitear y subir a GitHub. No agregues una fila para un archivo sin `git add`, ni dejes en el índice una solución que no esté comiteada y pusheada. No ejecutes `git add`.

Al agregar o modificar una implementación que ya esté en ese listado, actualiza su fila en `LeetCode/README.md`. Una fila por archivo. Inserta la fila en `## 📚 Solutions Index` y, si el enfoque es nuevo, su lugar en `## 🧠 Topics` según `### Orden`. Agrega la misma fila a `## 🔢 Solutions by ID`, ordenada solo por ID y después por versión. Si un dato no existe, la celda queda en `-`. El `LeetCode Solution Link` del prompt, cuando es válido, va en la columna `LeetCode Solution`. Si la respuesta es No, esa celda queda en `-`.

### Orden

Fuente de verdad del orden de `LeetCode/README.md`. Las tablas de `## 📚 Solutions Index` y la lista de `## 🧠 Topics` siguen los puntos 1 a 5. `## 🔢 Solutions by ID` es la excepción del punto 6.

1. **Grupo:** técnica, estructura de datos, algoritmo y después heurística. En el README los títulos son Techniques, Data Structures, Algorithms y Heuristics.
2. **Tópico:** dentro del grupo, del que aprende un principiante al de un experto: Math, Strings, Arrays, Matrices, Linked Lists, Sorting, Trees, Graphs, Geometry, Discrete Maths. Es el tema principal del problema, el mismo en todas sus versiones, y va en la columna `Topic`. Un tópico nuevo se inserta en esta lista donde correspondería aprenderlo. No inventes un tópico que el problema no tenga.
3. **Enfoque:** dentro del tópico, del más inicial para un principiante al más difícil. Un enfoque nuevo se inserta en ese lugar, en la tabla y en `## 🧠 Topics`. No lo dejes al final si pertenece antes. No inventes enfoques que el índice no tenga. El mismo enfoque puede repetirse en un tópico posterior.
4. **Dificultad:** dentro de un enfoque, Easy, después Medium y después Hard.
5. **Desempate:** mismo tópico, enfoque y dificultad, por ID y después por versión. Una fila sin número de versión va primero. `v2` va antes de `v2-2`. **optimal** no cambia este orden. Si el ID y la versión también empatan, conserva el orden relativo actual.
6. **Índice por ID:** `## 🔢 Solutions by ID` es una sola tabla, en su propia sección. Tiene las mismas implementaciones y no lleva la columna `Topic`. Su único orden es ID y después versión. No la reagrupes por grupo, tópico ni enfoque.

### Commit

`Dame el commit para el problema actual`

Nunca ejecutes `git add` ni `git commit`. Ni siquiera cuando el validador ya pasó. Solo muestra los dos comandos para copiar y pegar, y solo después de que el validador pase. Antes de eso, valida:

1. La carpeta es `LeetCode/{id}-{slug}/` y cada archivo es `{id}-{slug}-v{n}.py`, `{id}-{slug}-v{n}-{k}.py` o `{id}-{slug}-v{n}_OPTIMAL_{TAG}.py`.
2. Si hay más de una versión, lee cada archivo. Si falta el sufijo, proponlo a partir del contenido: `_BFS`, `_DFS`, `_UNION_FIND`, y el equivalente para el algoritmo, la estructura de datos, la técnica o la heurística usada.
3. Con más de una versión, lee el código y verifica que la sintaxis y la implementación correspondan al algoritmo del sufijo. Compara tiempo y memoria. Si se puede, consulta la web para afirmar cuál es la solución óptima que LeetCode espera en sus límites. Propón `_OPTIMAL_` solo en el archivo cuyo contenido es realmente esa solución, después de la versión y antes de los tags. Si ninguno lo es, propón `_OPTIMAL_` en la más eficiente cuyo código sí está bien implementado. Una sola versión no recibe este sufijo.
4. Si algo no cumple, muestra el renombre propuesto y detente. No entregues los comandos.
5. Si el usuario dice que el formato actual está bien, el validador pasa con los nombres actuales.
6. Si acepta el cambio, renombra primero. El validador pasa con los nombres nuevos.
7. Con el validador superado, si el usuario aún no dio un LeetCode Solution Link, pregunta exactamente: "¿Ya publicaste la solución en LeetCode? Proporciona el LeetCode Solution Link o responde No para continuar sin él." Detente y espera la respuesta. No entregues los comandos en ese turno.
8. Si da un enlace, valida que corresponda a este problema y a la solución actual. Si no corresponde, dilo y espera. Si responde No, sigue sin enlace. Revisa `git diff --cached --name-only`. Si la implementación no está agregada, no actualices `LeetCode/README.md` y dile que primero haga `git add` de esos archivos. Si ya está agregada, actualiza su fila e insértala según `### Orden`.
9. Lee `### Orden` en este archivo. Verifica que las tablas de `## 📚 Solutions Index` y la lista de `## 🧠 Topics` siguen los puntos 1 a 5, y que `## 🔢 Solutions by ID` sigue el punto 6. Si una fila o un enfoque está fuera de lugar, muévelo a la posición que indica. Si no puedes ubicarlo, detente. Con el orden cumplido, entrega los dos comandos para copiar y pegar. No los ejecutes.

Un problema por commit: su carpeta y `LeetCode/README.md`. Sin enlace, el mensaje es una sola línea y no hay línea en blanco antes de `EOF`. Con un enlace válido, deja una línea en blanco y agrega `LeetCode Solution Link:`. No dejes otra línea en blanco antes de `EOF`.

`LeetCode - SOLVED PROBLEM: {id}. {Título} (Lang: Python3 - v1, v2 & OPTIMAL SOLUTION v3) [#Tag][#Tag].`

- Las versiones salen de los archivos, en orden numérico (`v1`, `v2`, `v3-2`). `_OPTIMAL_` no cambia ese orden.
- Con varias versiones, `OPTIMAL SOLUTION` nombra la que lleva `_OPTIMAL_`. Con una sola versión, lista esa versión y no agregues `OPTIMAL SOLUTION`.
- Los tags son los temas de LeetCode de los algoritmos presentes, en PascalCase y sin espacios.

```bash
git add LeetCode/{id}-{slug} LeetCode/README.md
```

Sin enlace:

```bash
git commit -S -m "$(cat <<'EOF'
LeetCode - SOLVED PROBLEM: {id}. {Título} (Lang: Python3 - v1, v2 & OPTIMAL SOLUTION v3) [#Tag][#Tag].
EOF
)"
```

Con enlace válido:

```bash
git commit -S -m "$(cat <<'EOF'
LeetCode - SOLVED PROBLEM: {id}. {Título} (Lang: Python3 - v1, v2 & OPTIMAL SOLUTION v3) [#Tag][#Tag].

LeetCode Solution Link: {solution_url}
EOF
)"
```

## Commits de configuración

Aplica a cambios del repo que no son la solución de un problema: `AGENTS.md`, `README.md`, otros Markdown y archivos de configuración de AI. No ejecutes `git add` ni `git commit`. Entrega dos comandos separados, listos para copiar.

El mensaje es una sola línea y no hay línea en blanco antes de `EOF`. Empieza con `Add` si el archivo es nuevo, o con `Update` si ya existía. La ruta va entre comillas simples. Después va `with`, el nombre del cambio en Title Case y un punto final. Todo verbo de cambio va en mayúscula inicial, también cuando no es la primera palabra: `Add`, `Update`, `Fix`, `Remove`, `Delete`, `Modify`. Si la conjunción final del texto es `, and`, escríbela `&`.

`Add 'AGENTS.md' with Repo Context and LeetCode Workflow.`

`Update 'AGENTS.md' with Optimal Check and Fix LeetCode #1971 file v3 suffix from 3b04903.`

Si el cambio corrige un archivo que ya entró en un commit, cita el hash de ese commit para que GitHub lo enlace. El `git add` incluye solo los archivos de este cambio.

```bash
git add AGENTS.md
```

```bash
git commit -S -m "$(cat <<'EOF'
Update 'AGENTS.md' with Repo Config Commit Format.
EOF
)"
```
