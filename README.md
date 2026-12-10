# hoass · Home Assistant en Instalaciones Domóticas (2MT)

Material de clase del bloque de **Home Assistant** del módulo de Instalaciones Domóticas (grupo 2MT), I.E.S. Trinidad Arroyo (Palencia).

## Temas

| Tema | Qué es | Documento |
|---|---|---|
| **Tema 1 · Home Assistant** | Qué es Home Assistant, cómo está hecho y MQTT; nuestro servidor de prácticas; Práctica 1 (luz, persiana, tiempo y LOGO, con el Marketplace y la integración Siemens S7 PLC) | [`tema1/2MT-HA-teoria.pdf`](tema1/2MT-HA-teoria.pdf) · [`tema1/2MT-HA-servidor.pdf`](tema1/2MT-HA-servidor.pdf) · [`tema1/2MT-HA-P1.pdf`](tema1/2MT-HA-P1.pdf) |
| **Tema 2 · Configuración de IA con Home Assistant** | opencode, git, MCP, uso de skills y vibecoding (riesgos y buenas prácticas) | [`tema2/2MT-HA-T2-ia.pdf`](tema2/2MT-HA-T2-ia.pdf) · [`tema2/2MT-HA-P2.pdf`](tema2/2MT-HA-P2.pdf) (Práctica 2: tu tema en GitHub) |

Hojas sueltas: [`hojas/2MT-HA-hoja1-tu-home-assistant.pdf`](hojas/2MT-HA-hoja1-tu-home-assistant.pdf) (cómo entrar, normas y dispositivos) y [`hojas/2MT-HA-hoja2-chuleta-mqtt.pdf`](hojas/2MT-HA-hoja2-chuleta-mqtt.pdf) (chuleta MQTT de los dispositivos virtuales).

Tests: [`test_ha.html`](test_ha.html), 100 preguntas del Tema 1 (Home Assistant, MQTT, nuestro servidor y la Práctica 1), con el mismo motor que los tests de la web de Domótica. `index.html` es una portada sencilla con todo.

## Temas de los alumnos

Cada alumno hace un tema con IA en `alumnos/NN-…/index.html` (13 temas), partiendo de `alumnos/00-plantilla/`, en su rama `tema-NN`, y lo entrega con una petición de cambios. Normas para la IA en [`AGENTS.md`](AGENTS.md); instrucciones en la Práctica 2.

## Estructura

```
tema1/      Tema 1 en PDF (teoría, servidor, práctica 1)
tema2/      Tema 2 en PDF (y sus prácticas, cuando estén)
alumnos/    los 13 temas de los alumnos (uno por carpeta) y la plantilla
hojas/      hojas de una cara para tener al lado del ordenador
index.html  portada: temas, hojas y tests
test_ha.html  test del Tema 1 (se queda en la raíz)
fuentes/    de dónde salen los documentos: estilo_ha.py (estilo común de los Word),
            gen/ (un generador por documento), fig/ (figuras) y test/ (preguntas y montaje del test)
```

## Normas de este repositorio

- Es **público**: aquí no va **nada del profesorado** (soluciones, credenciales, operación del servidor), **ninguna contraseña** y **ningún dato personal**. Las direcciones internas del aula sí aparecen: solo valen dentro de la red del instituto.
- Los documentos se suben **solo en PDF**. Los Word (`.docx`) no se suben: están fuera de git.
- Los PDF salen de los generadores de `fuentes/gen/` (Python con python-docx y LibreOffice). Tienen rutas de la sesión en la que se hicieron (`/home/claude/...`): para regenerarlos hay que ajustarlas.

## Qué falta

- Práctica de opencode y MCP en la VM de Home Assistant y práctica de los dos dashboards (tablet y móvil).
