# -*- coding: utf-8 -*-
"""Genera la Práctica 2 de Home Assistant (alumnado): 2MT-HA-P2.docx y .pdf.
Cuenta de GitHub, opencode conectado a GitHub y el tema de cada alumno (13 temas, uno por alumno),
que se publica en la web del repositorio hoass mediante una petición de cambios (pull request).
Uso: python3 gen_p2.py [carpeta_salida]   (por defecto, ../../_salida)"""
import os
import sys

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(AQUI))  # fuentes/
import estilo_ha as E
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch

SAL = sys.argv[1] if len(sys.argv) > 1 else os.path.join(AQUI, "..", "..", "_salida")
os.makedirs(SAL, exist_ok=True)
FIG = os.path.join(AQUI, "..", "fig", "p2_flujo.png")
REPO = "BernardoTorio/hoass"
WEB = "https://bernardotorio.github.io/hoass/"

# Los 13 temas: (nº, carpeta, título, qué debe verse, qué hay que explicar)
TEMAS = [
    (1, "01-mqtt", "Mensajes MQTT",
     "Mensajes que viajan del sensor al broker y del broker a los que están suscritos.",
     "Broker, tema, publicar, suscribirse, comodines + y #."),
    (2, "02-zigbee", "La red Zigbee en malla",
     "Coordinador, routers y dispositivos; quitas un enchufe y el mensaje busca otro camino.",
     "Coordinador, router, dispositivo final, malla, alcance."),
    (3, "03-plano-vivienda", "El plano de la casa",
     "Plano de una vivienda: tocas una habitación y se enciende su luz; cada aparato muestra su estado.",
     "Dashboard, entidad, estado, áreas."),
    (4, "04-automatizaciones", "Disparador, condición y acción",
     "Una automatización montada por bloques que se ilumina cuando se cumple.",
     "Disparador, condición, acción, ejemplos de casa."),
    (5, "05-persiana", "La persiana motorizada",
     "Persiana que sube, baja y para, con su posición en % y los finales de carrera.",
     "Subir, bajar, parar, posición, finales de carrera, por qué no se sube y baja a la vez."),
    (6, "06-termostato", "La calefacción con termostato",
     "Termómetro, temperatura deseada y caldera que se enciende y se apaga con el tiempo.",
     "Consigna, temperatura actual, margen para que no encienda y apague sin parar."),
    (7, "07-iluminacion", "La luz inteligente",
     "Bombilla con brillo, color y luz cálida o fría que cambian al mover los mandos.",
     "Brillo, color RGB, temperatura de color, escenas de luz."),
    (8, "08-energia", "El panel de energía",
     "Un día de consumo de la casa: cada aparato con su barra, y la placa solar si la hay.",
     "Potencia frente a energía, enchufes con medida, qué gasta más."),
    (9, "09-alarma", "La alarma de casa",
     "Estados de la alarma (desarmada, en casa, ausente, disparada) con puertas y movimiento.",
     "Estados, sensores de puerta y de movimiento, retardo de entrada y salida."),
    (10, "10-dia-y-noche", "Sol, luna y escenas",
     "La casa cambia al amanecer y al anochecer: persianas, luces y sensor crepuscular.",
     "Sensor crepuscular, sol en Home Assistant, escenas."),
    (11, "11-agua", "Fuga de agua",
     "El sensor de inundación detecta agua, la electroválvula corta y llega un aviso al móvil.",
     "Sensor de inundación, electroválvula, notificaciones."),
    (12, "12-presencia", "El detector de presencia",
     "Zona de detección de un pasillo; la luz se enciende al pasar y se apaga tras un tiempo.",
     "Detector de presencia, temporización, luz ambiente."),
    (13, "13-ia-mcp", "Del chat a la luz",
     "El viaje de una petición: tú, opencode, el modelo de IA, MCP y Home Assistant.",
     "Agente, modelo, MCP, herramientas, permisos."),
]


def figura():
    C = E.mpl_estilo()
    fig, ax = plt.subplots(figsize=(7.6, 2.2))
    ax.set_xlim(0, 15.2); ax.set_ylim(0, 3.0); ax.axis("off")
    cajas = [
        (0.1, "Tu PC\nopencode en\ntu carpeta", "AZUL", "AZUL_CLARO"),
        (3.1, "Tu rama\ntema-NN\n(commits)", "MORADO", "MORADO_CLARO"),
        (6.1, "GitHub\npetición de\ncambios (PR)", "GRIS_OSCURO", "GRIS_CLARO"),
        (9.1, "El profesor\nla revisa\ny la acepta", "NARANJA", "OCRE_CLARO"),
        (12.1, "La web\nde clase\npublicada", "VERDE", "VERDE_CLARO"),
    ]
    for x, txt, b, f in cajas:
        ax.add_patch(FancyBboxPatch((x, 0.5), 2.6, 1.9, boxstyle="round,pad=0.06",
                                    fc=C.get(f, "#eeeeee"), ec=C[b], lw=1.6))
        ax.text(x + 1.3, 1.45, txt, ha="center", va="center", fontsize=9.5, color=C["GRIS_OSCURO"])
    for x, et in ((2.75, "commit"), (5.75, "push"), (8.75, ""), (11.75, "merge")):
        ax.annotate("", xy=(x + 0.33, 1.45), xytext=(x, 1.45),
                    arrowprops=dict(arrowstyle="-|>", color=C["GRIS_OSCURO"], lw=1.4))
        ax.text(x + 0.17, 2.6, et, fontsize=8.5, family="monospace", ha="center", color=C["GRIS_OSCURO"])
    fig.savefig(FIG, dpi=200); plt.close(fig)


figura()
doc = E.nuevo_documento("Práctica 2 de Home Assistant", "Tu tema en GitHub, hecho con IA",
                        titulo_corto="Práctica 2 · Tu tema en GitHub")
E.parrafo(doc, "**Número de tema:** ______     **Usuario de GitHub:** ______________________________",
          alineacion="izquierda", despues=4)

# ------------------------------------------------------------------ 1
E.h1(doc, "1. Qué vas a hacer")
E.parrafo(doc, "Todo el material de Home Assistant de clase está en un **repositorio de GitHub**, "
               f"`{REPO}`, y se ve como web en `{WEB}`. En esta práctica **cada uno de vosotros "
               "añade una página** a esa web: un tema de domótica con un **dibujo interactivo** "
               "(se toca y se mueve), sus explicaciones y **10 preguntas tipo test**. Sois 13 y hay 13 temas.")
E.parrafo(doc, "No vas a programar a mano: la página la escribe la IA (opencode) y tú la diriges, la "
               "pruebas y la corriges. Es justo lo que vimos en el Tema 2: opencode, git, skills y vibecoding.")
E.parrafo(doc, "**Qué vas a aprender:**", despues=0, juntos=True)
E.lista(doc, [
    "Crear tu cuenta de GitHub y dejarla segura.",
    "Conectar opencode con GitHub en tu PC.",
    "Trabajar en un repositorio **compartido** sin pisar el trabajo de los demás.",
    "Entregar con una **petición de cambios** (*pull request*) que revisa el profesor.",
    "Dirigir a la IA para que haga una página vistosa **y correcta**.",
])
E.imagen(doc, FIG, 16, pie="El camino de tu página: de tu PC a la web de clase.")
E.cajon(doc, "IDEA CLAVE", "Tú trabajas **solo en tu carpeta** y en **tu rama**. Nada llega a la web hasta "
                           "que el profesor revisa tu petición de cambios y la acepta.")

# ------------------------------------------------------------------ 2
E.h1(doc, "2. Crea tu cuenta de GitHub")
E.lista(doc, [
    "Entra en `https://github.com` y pulsa **Sign up**.",
    "**Correo: el tuyo personal**, no el del instituto. La cuenta del instituto desaparece cuando "
    "terminas el ciclo, y con ella perderías el acceso a GitHub y todo lo que hayas hecho.",
    "**Usuario:** piensa que lo verán empresas dentro de unos años. Nada de motes raros: "
    "mejor algo como `nombre-apellido` o parecido.",
    "Contraseña larga que **no** uses en ningún otro sitio.",
    "Confirma el correo con el código que te llega.",
], numerada=True)
E.cajon(doc, "¡OJO!", [
    "El repositorio de clase es **público**: lo que subas lo puede ver cualquiera.",
    "- Activa **«Keep my email addresses private»** en *Settings → Emails*. Así tus commits no enseñan tu correo.",
    "- No pongas en tu página tu nombre completo, tu foto ni nada personal. Firma con tu **número de tema**.",
])
E.h2(doc, "2.1. Verificación en dos pasos")
E.parrafo(doc, "GitHub pide verificación en dos pasos a quien sube código. Actívala ya: *Settings → "
               "Password and authentication → Enable two-factor authentication*. Usa una app de códigos en el "
               "móvil, por ejemplo **Microsoft Authenticator** (la misma de tu cuenta del instituto) o la de Google.")
E.cajon(doc, "¡OJO!", "Guarda los **códigos de recuperación** que te da GitHub (descárgalos o apúntalos en papel). "
                      "Si pierdes el móvil, son la única forma de volver a entrar.")
E.h2(doc, "2.2. Únete al repositorio de clase")
E.lista(doc, [
    "Dale tu **usuario** de GitHub al profesor (escríbelo arriba en esta hoja).",
    "Te llegará un correo de invitación como **colaborador** de `" + REPO + "`. Acéptalo: **caduca en 7 días**.",
    "Comprueba que, al entrar en el repositorio, ya no te pone que es de solo lectura.",
], numerada=True)

# ------------------------------------------------------------------ 3
E.h1(doc, "3. Prepara tu PC y conecta opencode con GitHub")
E.parrafo(doc, "Necesitas tres programas. Si el PC del aula ya los tiene, salta a la tabla siguiente.")
E.tabla(doc, ["Programa", "Para qué", "Dónde"], [
    ["**Git**", "Lleva el historial y hace los commits.", "`https://git-scm.com` (Git for Windows, todo por defecto)"],
    ["**GitHub CLI** (`gh`)", "Conecta tu PC con tu cuenta y crea las peticiones de cambios.", "`https://cli.github.com`"],
    ["**opencode**", "La IA que escribe tu página.", "`https://opencode.ai/download` (aplicación de escritorio)"],
], anchos_cm=[3.4, 6.4, 7.2])
E.h2(doc, "3.1. Inicia sesión en GitHub desde el PC")
E.parrafo(doc, "Esto lo haces **tú**, una sola vez, en el terminal (no en opencode): son tus credenciales.")
E.bloque_codigo(doc, "gh auth login\n"
                     "   ? Where do you use GitHub?            GitHub.com\n"
                     "   ? Preferred protocol for Git?          HTTPS\n"
                     "   ? Authenticate Git with credentials?  Yes\n"
                     "   ? How would you like to authenticate?  Login with a web browser\n"
                     "gh auth status", titulo="Terminal (PowerShell)")
E.parrafo(doc, "Te dará un código de 8 letras y abrirá el navegador: pégalo, entra con tu cuenta y autoriza. "
               "`gh auth status` debe decir *Logged in to github.com account* y tu usuario.")
E.h2(doc, "3.2. Dile a git quién eres")
E.parrafo(doc, "Cada commit lleva un nombre y un correo. Usa tu usuario y el **correo privado** que te da GitHub "
               "en *Settings → Emails* (acaba en `@users.noreply.github.com`):")
E.bloque_codigo(doc, 'git config --global user.name "tu-usuario"\n'
                     'git config --global user.email "12345678+tu-usuario@users.noreply.github.com"')
E.h2(doc, "3.3. Abre opencode escribiendo solo «opencode»")
E.parrafo(doc, "La aplicación de escritorio se abre desde el menú Inicio. Para abrirlo también desde **PowerShell**, "
               "instala una sola vez la versión de terminal:")
E.bloque_codigo(doc, "winget install --id Anomaly.OpenCode", titulo="PowerShell (una sola vez)")
E.parrafo(doc, "**Cierra PowerShell y ábrelo otra vez**: si no, no encuentra el programa nuevo. Desde entonces, entra en "
               "tu carpeta y escribe solo `opencode`:")
E.bloque_codigo(doc, "cd $HOME\\Documents\\hoass\nopencode", titulo="PowerShell (cada día, con el repositorio ya bajado)")
E.cajon(doc, "PISTA", "Si sale «opencode no se reconoce…», escribe `winget list opencode`. Si **aparece**, está instalado: "
                      "cierra todas las ventanas de PowerShell y abre una nueva. Si **no aparece**, repite la instalación.")
E.h2(doc, "3.4. Baja el repositorio y ábrelo con opencode")
E.bloque_codigo(doc, "cd $HOME\\Documents\n"
                     f"gh repo clone {REPO}")
E.lista(doc, [
    "Abre opencode en la carpeta `Documents\\hoass`: con `cd hoass` y `opencode`, o eligiéndola en la aplicación.",
    "Elige un **modelo gratuito** (como en el Tema 2).",
    "Primera orden: *«Lee AGENTS.md y dime en tres frases qué normas tengo que cumplir»*. "
    "Ese fichero tiene las normas del repositorio, y opencode lo lee en cada sesión.",
    "Segunda: *«Ejecuta `gh auth status` y `git status` y dime si todo está bien»*.",
], numerada=True)
E.cajon(doc, "¡OJO!", ["Si el PC del aula es **compartido**, al acabar cada día cierra tu sesión:",
                       "- `gh auth logout` en el terminal.",
                       "- Si no, el siguiente que se siente podrá subir cosas **en tu nombre**."])
E.cajon(doc, "¿POR QUÉ?", "¿Por qué el inicio de sesión lo haces tú y no la IA? Porque el código y la contraseña "
                          "son **tuyos**. A la IA nunca le das contraseñas ni tokens: solo usa la sesión que ya está abierta.")

E.h2(doc, "3.5. Descubre opencode preguntándole a opencode")
E.parrafo(doc, "Nadie se sabe un programa entero: lo importante es **saber encontrar** lo que necesitas. Imagina que la IA "
               "te da una respuesta muy larga y la quieres en un documento. Seleccionarla con el ratón es lento y se "
               "pierde parte. **opencode ya sabe hacerlo solo con el teclado.** Descubre cómo, en la versión de terminal:")
E.tabla(doc, ["Descubre cómo…", "Teclas u orden", "¿Probado?"], [
    ["1. Ver la **lista de todo** lo que puede hacer opencode", "", ""],
    ["2. **Copiar entera** la última respuesta, sin ratón", "", ""],
    ["3. **Buscar** una palabra dentro de la conversación", "", ""],
    ["4. Sacar la **conversación completa** a un editor de texto", "", ""],
], anchos_cm=[8.6, 5.8, 2.6])
E.cajon(doc, "PISTA", ["No busques la solución en un compañero: búscala en opencode.",
                       "- Mira lo que pone **debajo del recuadro** donde escribes: ahí hay una tecla que lo abre casi todo.",
                       "- Algunos atajos son **dos pulsaciones seguidas**: primero una combinación, la sueltas, y después una letra.",
                       "- Pregúntale a él: *«Busca en tu documentación oficial qué atajos de teclado tienes para copiar "
                       "mensajes. Dime de qué página lo sacas»*."])
E.cajon(doc, "¡OJO!", "La IA puede **inventarse un atajo**. Solo vale si lo has probado tú y funciona: entonces marca la última columna.")
E.parrafo(doc, "Contesta en una hoja aparte y entrégala al profesor con la tabla rellena:")
E.lista(doc, [
    "Pide una respuesta con un título, una lista y una tabla. Cópiala con tu atajo y pégala en el Bloc de notas. "
    "¿Qué se ha conservado? ¿Qué son los símbolos `#`, `**` y `|` que aparecen?",
    "¿Te dio la IA algún atajo que no funcionaba? ¿Cómo lo comprobaste?",
    "**Para investigar:** ¿se puede copiar también una respuesta **anterior**, no solo la última? Explica cómo lo has probado.",
    "**Reto:** los atajos se pueden cambiar. ¿En qué fichero? No lo cambies en un PC compartido: solo averígualo.",
], numerada=True)

# ------------------------------------------------------------------ 4
E.h1(doc, "4. Trabajar en el repositorio compartido")
E.parrafo(doc, "Las órdenes de git las ejecuta opencode. Tú tienes que saber **qué pedir y en qué orden**:")
E.tabla(doc, ["Cuándo", "Lo que le pides a opencode", "Lo que ejecuta"], [
    ["Primer día", "«Crea la rama `tema-NN` y cámbiate a ella»", "`git switch -c tema-NN`"],
    ["Al empezar cada día", "«Trae lo último de GitHub y vuelve a mi rama»", "`git switch main`, `git pull`, `git switch tema-NN`"],
    ["Al acabar algo que funciona", "«Haz commit de mi carpeta con un mensaje que lo explique»", "`git add alumnos/NN-…`, `git commit -m …`"],
    ["Al acabar el día", "«Sube mi rama a GitHub»", "`git push -u origin tema-NN`"],
    ["Para entregar", "«Crea la petición de cambios de mi rama a main»", "`gh pr create`"],
], anchos_cm=[3.2, 7.0, 6.8], mono_cols=())
E.cajon(doc, "IDEA CLAVE", ["Tres normas para no pisar a nadie:",
                            "- Solo tocas **tu carpeta**: `alumnos/NN-…/`.",
                            "- Nunca trabajas en `main`: siempre en **tu rama**.",
                            "- Nunca subes directamente a `main`: entregas con una **petición de cambios**."])
E.cajon(doc, "PISTA", "Si opencode quiere tocar algo fuera de tu carpeta (la portada, otro tema, `AGENTS.md`), "
                      "dile que **no**. Ese es su error más típico en un repositorio compartido.")

# ------------------------------------------------------------------ 5
E.h1(doc, "5. Tu tema")
E.parrafo(doc, "Cada uno tiene un número y una carpeta. En ella hay ya un `index.html` «en construcción» que tienes "
               "que sustituir por tu página. La plantilla `alumnos/00-plantilla/index.html` es el punto de partida: "
               "ya tiene el estilo, el botón **← Índice**, el modo claro/oscuro y el test.")
E.tabla(doc, ["Nº", "Tema", "Lo que debe verse (lo vistoso)", "Lo que hay que explicar"],
        [[str(n), "**" + t + "**\n`" + c + "`", v, x] for n, c, t, v, x in TEMAS],
        anchos_cm=[1.0, 4.2, 6.4, 5.4], tam=8.5, centrar_cols=(0,))
E.h2(doc, "5.1. Lo que tiene que tener tu página")
E.lista(doc, [
    "**Arriba, el dibujo interactivo**: se actúa tocando los elementos del dibujo, y se ve el efecto (se mueve, se enciende, cambia).",
    "**Debajo, las explicaciones** en cajones de colores, con frases cortas y sin fórmulas.",
    "**10 preguntas tipo test** al final (a, b, c, d; una sola buena), con la buena repartida entre las cuatro letras.",
    "Botón **← Índice** que vuelve a la portada (también con la tecla Esc) y modo claro/oscuro.",
    "Un solo fichero `index.html`: sin imágenes copiadas de internet. Los dibujos los hace la IA (SVG o canvas).",
    "Funciona **en el móvil** (pruébalo con la ventana estrecha).",
])
E.h2(doc, "5.2. Cómo pedírselo a opencode")
E.parrafo(doc, "Empieza con el agente **Plan** (piensa y no toca nada) y pasa a **Build** cuando el plan te guste:")
E.bloque_codigo(doc, "Soy el tema 05. Lee AGENTS.md y @alumnos/00-plantilla/index.html.\n"
                     "Quiero una página sobre la persiana motorizada: una persiana que sube, baja y para\n"
                     "al tocar tres botones, que muestre la posición en % y los dos finales de carrera.\n"
                     "Debajo, cajones que expliquen cada parte. Hazme primero un plan, sin escribir nada.",
                titulo="Ejemplo de primera petición")
E.cajon(doc, "EN EL TALLER", ["El ciclo es siempre el mismo:",
                              "- Pide **una cosa** cada vez.",
                              "- **Pruébala** en el navegador (doble clic en tu `index.html`).",
                              "- Si funciona, **commit**. Si no, díselo con detalle o vuelve atrás con `/undo`.",
                              "- Lo que explique la página, **compruébalo tú**: la IA se equivoca con seguridad."])
E.cajon(doc, "¡OJO!", "Tu página la va a leer toda la clase y saldrá en el test. Un dato falso escrito por la IA "
                      "es **tu** error, no el de la IA.")

# ------------------------------------------------------------------ 6
E.h1(doc, "6. Entrega y lo que se valora")
E.lista(doc, [
    "Pide a opencode la **petición de cambios** de tu rama a `main`, con un título como «Tema 05: la persiana motorizada».",
    "El profesor la revisa. Si te pide cambios, los haces en **la misma rama**, commit y push: la petición se actualiza sola.",
    f"Cuando la acepte, tu página saldrá en la portada de `{WEB}` en un par de minutos.",
], numerada=True)
E.tabla(doc, ["Qué", "Cuánto"], [
    ["Cuenta de GitHub segura (dos pasos, correo privado) y PC conectado", "10 %"],
    ["Trabajo limpio con git: tu rama, solo tu carpeta, commits con mensajes claros", "20 %"],
    ["Dibujo interactivo: funciona, se entiende y es vistoso", "30 %"],
    ["Explicaciones correctas y fáciles de leer", "25 %"],
    ["10 preguntas tipo test bien hechas", "15 %"],
], anchos_cm=[13.5, 3.5], centrar_cols=(1,))

ruta = E.guardar(doc, os.path.join(SAL, "2MT-HA-P2.docx"))
print(E.a_pdf(ruta))
