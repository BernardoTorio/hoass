# Normas para la IA (opencode) de los alumnos de 2MT

Este repositorio es la web de clase de Home Assistant (Instalaciones Domóticas, 2MT). Es **público**. Cada alumno hace **un tema**, en su carpeta `alumnos/NN-…/`, siguiendo la Práctica 2 (`tema2/2MT-HA-P2.pdf`).

## Dónde se puede escribir
- **Solo** en la carpeta del tema del alumno: `alumnos/NN-…/`. Pregunta el número de tema si no lo sabes.
- **Nunca** toques: `index.html`, `README.md`, `AGENTS.md`, `CLAUDE.md`, `tema1/`, `tema2/`, `hojas/`, `fuentes/`, `test_ha.html`, ni la carpeta de otro alumno ni `alumnos/00-plantilla/`.
- Si para algo hiciera falta tocar fuera de la carpeta, **para y díselo al alumno**: lo hace el profesor.

## git
- Se trabaja en la rama `tema-NN`, nunca en `main`. Nada de `git push` a `main`, `--force`, `reset --hard` ni reescribir historial.
- Al empezar: `git switch main`, `git pull`, `git switch tema-NN` (y `git merge main` si hace falta).
- `git add` solo de la carpeta del tema. Mensajes de commit en español que digan qué cambia.
- Se entrega con `gh pr create --base main` desde la rama `tema-NN`. No se aceptan ni se fusionan peticiones de cambios: eso lo hace el profesor.
- Nunca pidas, leas ni escribas contraseñas, tokens o claves. La sesión de `gh` ya la abrió el alumno.

## Cómo es la página
- Un solo fichero `alumnos/NN-…/index.html`, autocontenido (solo Google Fonts por fuera). Parte de `alumnos/00-plantilla/index.html` y mantén su estilo, su barra superior con **← Índice** (`../../index.html#alumnos`, también con Esc) y el modo claro/oscuro.
- **Arriba, el dibujo interactivo** (SVG o canvas hecho por ti): se actúa tocando los elementos del dibujo y se ve el efecto animado. **Debajo, las explicaciones** en cajones (IDEA CLAVE, ¡OJO!, EJEMPLO, EN EL TALLER, PISTA, ¿POR QUÉ?), nunca en una columna lateral.
- Al final, **10 preguntas tipo test** (a, b, c, d; una sola buena), con la buena repartida entre las letras y sin que la buena sea siempre la más larga.
- Debe funcionar en el móvil (400 px de ancho).
- Nada de imágenes, textos ni código copiados de internet. Nada personal: ni nombres completos, ni fotos, ni correos, ni direcciones de casa. Se firma con el número de tema.

## Cómo se escribe
- Para alumnos de FP de grado medio (16-17 años): español de España, frases cortas, **sin fórmulas**.
- Colores de esquemas: 230 V fase marrón y neutro azul; 12 V positivo rojo y negativo negro.
- Si no estás seguro de un dato técnico, dilo en vez de inventarlo.
