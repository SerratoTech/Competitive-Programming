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

`{id}-{slug}-v3_OPTIMAL_UNION_FIND.py`

- Versión: `-v1`, `-v2`, `-v3`, `-v3-2`, `-v4`, `-v4-1`, `-v4-2`, `-v4-3`, `-v5`. La base es `-v{n}` y la variante es `-v{n}-{k}`.
- Algoritmo al final, en mayúsculas, unido con `_`: `_BFS`, `_DFS`, `_UNION_FIND`. El sufijo nombra el algoritmo, la estructura de datos, la técnica o la heurística usada.
- `_OPTIMAL_` marca una sola versión, y solo si su código implementa esa solución. Solo se asigna cuando hay más de una (`v1`, `v2`, `v3-2`, …). Va después de la versión y antes de los tags: `-v3_OPTIMAL_UNION_FIND`, `-v3-2_OPTIMAL_DFS`.
- Con una sola versión y sin algoritmo definido, el archivo se queda en `-v1.py`. No lleva `_OPTIMAL_`.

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
8. Si da un enlace, valida que corresponda a este problema y a la solución actual. Si no corresponde, dilo y espera. Si responde No, sigue sin enlace. Solo entonces entrega los dos comandos para copiar y pegar. No los ejecutes.

Un problema por commit, solo su carpeta. Sin enlace, el mensaje es una sola línea y no hay línea en blanco antes de `EOF`. Con un enlace válido, deja una línea en blanco y agrega `LeetCode Solution Link:`. No dejes otra línea en blanco antes de `EOF`.

`LeetCode - SOLVED PROBLEM: {id}. {Título} (Lang: Python3 - v1, v2 & OPTIMAL SOLUTION v3) [#Tag][#Tag].`

- Las versiones salen de los archivos, en orden numérico (`v1`, `v2`, `v3-2`). `_OPTIMAL_` no cambia ese orden.
- Con varias versiones, `OPTIMAL SOLUTION` nombra la que lleva `_OPTIMAL_`. Con una sola versión, lista esa versión y no agregues `OPTIMAL SOLUTION`.
- Los tags son los temas de LeetCode de los algoritmos presentes, en PascalCase y sin espacios.

```bash
git add LeetCode/{id}-{slug}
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
