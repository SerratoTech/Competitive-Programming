# Competitive Programming

Repositorio personal de soluciones de programación competitiva, estructuras de datos y algoritmos. Cada juez o concurso tiene su carpeta en la raíz: `LeetCode/`, `CODEFORCES/`, `UVa/`, `SPOJ/`, `omegaUp/`, `Project-Euler-Solutions/` y otras. Un problema suele vivir en su propia carpeta, con una o más versiones de la solución y, a veces, casos de prueba en `in/` y `out/`.

Este archivo es el contexto inicial al abrir el repo clonado en un IDE o editor con AI. Las reglas de nombres, versiones y commits de abajo aplican solo a LeetCode, y solo cuando se piden. En las demás carpetas, sigue el patrón que ya existe y no lo cambies salvo que se pida.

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

- Versión: `-v1`, `-v2`, `-v3`, `-v3-2`, `-v4`, `-v4-1`, `-v4-2`, `-v4-3`, `-v5`. La base es `-v{n}` y la variante es `-v{n}-{k}`.
- Algoritmo al final, en mayúsculas, unido con `_`: `_BFS`, `_DFS`, `_UNION_FIND`. El sufijo nombra el algoritmo, la estructura de datos, la técnica o la heurística usada.
- `OPTIMAL` e `INTERVIEW` solo si aplican: `_OPTIMAL`, `_INTERVIEW`.
- Con una sola versión y sin algoritmo definido, el archivo se queda en `-v1.py`.

### Commit

`Dame el commit para el problema actual`

Nunca ejecutes `git add` ni `git commit`. Ni siquiera cuando el validador ya pasó. Solo muestra los dos comandos para copiar y pegar, y solo después de que el validador pase. Antes de eso, valida:

1. La carpeta es `LeetCode/{id}-{slug}/` y cada archivo es `{id}-{slug}-v{n}.py` o `{id}-{slug}-v{n}-{k}.py`, con el sufijo `_TAG` si ya corresponde.
2. Si hay más de una versión, lee cada archivo. Si falta el sufijo, proponlo a partir del contenido: `_BFS`, `_DFS`, `_UNION_FIND`, y el equivalente para el algoritmo, la estructura de datos, la técnica o la heurística usada.
3. Si algo no cumple, muestra el renombre propuesto y detente. No entregues los comandos.
4. Si el usuario dice que el formato actual está bien, el validador pasa con los nombres actuales.
5. Si acepta el cambio, renombra primero. El validador pasa con los nombres nuevos.
6. Con el validador superado, entrega los dos comandos para copiar y pegar. No los ejecutes.

Un problema por commit, solo su carpeta. El mensaje es una sola línea, sin línea en blanco antes de `EOF`.

`LeetCode - SOLVED PROBLEM: {id}. {Título} (Lang: Python3 - v1, v2 & OPTIMAL SOLUTION v3) [#Tag][#Tag].`

- Las versiones salen de los archivos, en orden.
- `OPTIMAL SOLUTION` marca la versión cuyo nombre lleva `OPTIMAL`, o la que el usuario indique. Si ninguna está marcada, lista las versiones y no inventes una óptima.
- Los tags son los temas de LeetCode de los algoritmos presentes, en PascalCase y sin espacios.

```bash
git add LeetCode/{id}-{slug}
```

```bash
git commit -S -m "$(cat <<'EOF'
LeetCode - SOLVED PROBLEM: {id}. {Título} (Lang: Python3 - v1, v2 & OPTIMAL SOLUTION v3) [#Tag][#Tag].
EOF
)"
```
