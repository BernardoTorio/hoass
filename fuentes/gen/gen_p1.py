#!/usr/bin/env python3
"""Genera la Práctica 1 de Home Assistant (alumnado): 2MT-HA-P1.docx y .pdf.

Uso:  python3 gen_p1.py
Datos: /home/claude/material-ha/_trabajo/ficha-comun.md (fuente única).
"""
import os
import sys
sys.path.insert(0, "/home/claude/herr")
import estilo_ha as E
from docx.shared import Pt, Cm

SALIDA = "/home/claude/material-ha/alumnado/2MT-HA-P1.docx"


def pregunta(doc, n, texto, renglones=2):
    """Pregunta y renglones punteados en una sola tabla que no se parte entre páginas."""
    ancho = doc._ancho_cm
    t = doc.add_table(rows=renglones + 1, cols=1)
    E._tabla_sin_bordes(t)
    E._tabla_ancho_fijo(t, [ancho])
    for i, fila in enumerate(t.rows):
        c = fila.cells[0]
        p = c.paragraphs[0]
        E._espaciado(p, 0, 0, 1.0)
        if i < renglones:
            p.paragraph_format.keep_with_next = True
        if i == 0:
            E._fila_no_partir(fila)
            E._celda_margenes(c, 0, 0, 0, 0)
            E.texto_rico(p, f"**{n}.** {texto}")
        else:
            E._fila_no_partir(fila, alto_cm=0.56, exacto=True)
            E._celda_margenes(c, 0, 340, 0, 0)
            E._celda_bordes(c, bottom=("dotted", 6, "8C8C8C"))
    E._hueco(doc, 5)



doc = E.nuevo_documento(
    "Práctica 1 de Home Assistant",
    "Tu dashboard: luz, persiana, tiempo y LOGO",
    titulo_corto="Práctica 1 · Luz, persiana, tiempo y LOGO",
)

E.parrafo(doc, "**Grupo:** ______     **Nombre:** ______________________________________________", alineacion="izquierda", despues=4)

# ------------------------------------------------------------------ 1
E.h1(doc, "1. Qué vas a hacer")
E.parrafo(doc, "Vas a crear en tu Home Assistant un **dashboard nuevo** con **tres cosas**: una **luz**, una "
               "**persiana** y **el tiempo con la hora**. Cada una con una tarjeta que **no viene de serie**: "
               "se instala desde el **Marketplace** de Home Assistant (la tienda de añadidos de la comunidad, lo que "
               "antes se llamaba HACS). Además, conectaréis Home Assistant con el **PLC LOGO!** del aula. "
               "**Cada uno del grupo hace su propio dashboard**, a la vez, y todos hacéis lo mismo.")
E.parrafo(doc, "**Qué vas a aprender:**", despues=0, juntos=True)
E.lista(doc, [
    "Crear un dashboard nuevo sin estropear el que ya viene hecho.",
    "Instalar una tarjeta del Marketplace y usarla.",
    "Añadir tarjetas, cambiar sus opciones y saber qué entidad usa cada una.",
    "Repartiros las instalaciones en un Home Assistant compartido.",
    "Conectar Home Assistant con un PLC de verdad y mandarle órdenes.",
])

# ------------------------------------------------------------------ 2
E.h1(doc, "2. Qué necesitas y normas")
E.lista(doc, [
    "Un ordenador del aula con navegador y tu **cuenta de GitHub**.",
    "La dirección de tu grupo (`http://10.202.51.8N`, donde N es tu número de grupo: el grupo 3 "
    "entra en `http://10.202.51.83`) y tu usuario (`userN`). Lo tienes en la hoja **«Tu Home Assistant»**.",
])
E.cajon(doc, "¡OJO!", [
    "Normas de esta práctica:",
    "- **Sin inteligencia artificial.** No uses ChatGPT, Copilot ni ningún otro asistente de IA. "
    "Sí puedes usar la ayuda de HA, la página de cada tarjeta, tus apuntes y al profesor.",
    "- **Cada uno, su dashboard.** Editad solo el vuestro: si dos cambian el mismo dashboard a la vez, "
    "lo que guarda uno puede borrar lo del otro.",
    "- **Del Marketplace se instala solo lo de la tabla**, y cada cosa **una sola vez** por grupo.",
    "- **No cambies la ubicación de la casa** ni las cuentas de usuario, y no toques Mosquitto ni la integración MQTT.",
    "- **El reset lo borra todo**, también lo instalado. Cuando el profesor hace el reset —normalmente entre "
    "clases—, tu VM vuelve a la instantánea `limpio`: haz la captura **antes de irte**.",
])

# ------------------------------------------------------------------ 3
E.h1(doc, "3. Paso a paso")

E.h2(doc, "Paso 1 · Repartid el trabajo")
E.parrafo(doc, "Lo que se instala del Marketplace vale para **todo el Home Assistant**: lo instala uno y lo usáis "
               "todos. Poneos de acuerdo **solo para esto**: **cada uno instala una tarjeta** (en los grupos de dos, "
               "uno instala dos). Después, cada uno hace **su** dashboard con las mismas tres cosas.")
E.tabla(doc, ["", "Instala", "Para", "Nombre"], [
    ["**A**", "**Slider Button Card**", "la luz", ""],
    ["**B**", "**Enhanced Shutter Card**", "la persiana", ""],
    ["**C**", "**Clock Weather Card**", "el tiempo y la hora", ""],
    ["**Uno**", "**Siemens S7 PLC** (integración)", "el LOGO (paso 8)", ""],
], anchos_cm=[1.2, 5.4, 4.0, 6.4], tam=9)
E.nota(doc, "Escribid vuestro nombre en la última columna. Todos usáis la misma luz, `light.tira_rgb`, y la misma "
            "persiana, `cover.p_cocina`.")

E.h2(doc, "Paso 2 · Instala tu tarjeta con tu cuenta de GitHub")
E.parrafo(doc, "Las tarjetas están en **GitHub**. Necesitas una cuenta: si no la tienes, créala ahora con tu **correo "
               "personal**, como explica el apartado 2 de la **Práctica 2**. Te servirá para las dos prácticas.")
E.tabla(doc, ["Instala", "Enlace del repositorio"], [
    ["Slider Button Card", "https://github.com/custom-cards/slider-button-card"],
    ["Enhanced Shutter Card", "https://github.com/marcelhoogantink/enhanced-shutter-card"],
    ["Clock Weather Card", "https://github.com/pkissling/clock-weather-card"],
    ["Siemens S7 PLC", "https://github.com/xtimmy86x/ha-s7plc"],
], anchos_cm=[5.0, 12.0], mono_cols=(1,), tam=9)
E.lista(doc, [
    "Ve a **Configuración → Marketplace**. La primera vez sale un aviso: léelo y acéptalo.",
    "Pulsa **Añadir desde enlace** y pega el enlace de **tu** tarjeta.",
    "Si te pide **Conectar con GitHub**, abre el enlace que te da, entra con tu cuenta, escribe el **código** y autoriza. "
    "Vuelve a HA: sigue solo.",
    "Abre la página de la tarjeta, fíjate en quién la hace y cuántos la usan, y pulsa **Instalar**.",
    "Recarga el navegador y **avisa a tus compañeros** para que recarguen también.",
], numerada=True)
E.imagen(doc, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "cap", "cap_github_codigo.png"), 6.5, "Conectar con GitHub. El código es distinto cada vez.")
E.imagen(doc, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "cap", "cap_marketplace.png"), 11.5,
         "Página de una tarjeta en el Marketplace: quién la hace, cuántos la usan y el botón Instalar.")
E.cajon(doc, "¿POR QUÉ?", "¿Por qué no instalamos todo lo que nos guste? Cada añadido lo hace una persona de la "
                          "comunidad, no Home Assistant: puede fallar al actualizar o dejar de mantenerse. En una "
                          "casa de verdad se instala **lo justo** y de autores con muchos usuarios.")

E.h2(doc, "Paso 3 · ¿Tienes ya una entidad del tiempo?")
E.parrafo(doc, "Para enseñar el tiempo, HA necesita una **entidad del tiempo** (`weather.…`). Ese dato lo da la "
               "integración **Met.no** (el instituto meteorológico de Noruega, gratis y sin registrarse).")
E.lista(doc, [
    "Mira en **Configuración → Dispositivos y servicios** si ya está Met.no (es **común al grupo**).",
    "**Si ya está:** busca qué entidad `weather.…` ha creado y apunta su `entity_id` (pregunta 1).",
    "**Si no está:** que la añada **solo uno** del grupo (si no, sale repetida), desde esa misma pantalla, "
    "con el botón para añadir una integración. Deja la ubicación que te propone.",
], numerada=True)

E.h2(doc, "Paso 4 · Crea tu dashboard")
E.parrafo(doc, "Los dashboards se crean desde **Configuración** (en el menú puede salir como *Paneles de control*). "
               "Crea uno **vacío, desde cero** y ponle de nombre **«Casa N · tus iniciales»**, con tu número "
               "de grupo (por ejemplo, «Casa 3 · ALM»). Haz que salga en la barra lateral.")

E.h2(doc, "Paso 5 · La luz")
E.parrafo(doc, "Añade una tarjeta **Slider Button Card** con la luz `light.tira_rgb`. Toda la tarjeta es un deslizador: "
               "comprueba que al arrastrar cambia el brillo y que al pulsar el icono se enciende y se apaga.")
E.cajon(doc, "PISTA", "Si al añadir una tarjeta no sale la del Marketplace, recarga el navegador (Ctrl + F5): "
                      "el navegador guarda la lista antigua.")

E.h2(doc, "Paso 6 · La persiana")
E.parrafo(doc, "Añade una tarjeta **Enhanced Shutter Card** con la persiana `cover.p_cocina`. Dibuja la ventana y la persiana: "
               "súbela, bájala, párala a mitad y llévala a una posición tocando el dibujo. Mira si el dibujo y el "
               "estado de la persiana (abierta, cerrada, en %) coinciden.")

E.h2(doc, "Paso 7 · El tiempo y la hora")
E.parrafo(doc, "Añade una tarjeta **Clock Weather Card** con tu entidad `weather.…`. Tiene que enseñar la hora, "
               "el tiempo de ahora y la **previsión de los próximos días**. Revisa **todas** sus opciones.")
E.cajon(doc, "EN EL TALLER", "**Si te sobra tiempo:** consigue que la hora salga **con segundos** (busca el "
        "formato de la hora en las opciones), o añade la tarjeta de serie *Tiempo* y compara las dos.")

E.h2(doc, "Paso 8 · El LOGO del aula")
E.parrafo(doc, "La integración **Siemens S7 PLC** habla directamente con el LOGO por la red. La **instala solo uno** "
               "del grupo (el de la última fila de la tabla), pero **cada uno conecta su propio LOGO**: admite varios a la vez.")
E.tabla(doc, ["Dato (te lo da el profesor)", "Valor"], [
    ["Dirección IP de **tu** LOGO", ""],
    ["Bit de mando en la memoria V del LOGO", "V____ . ____   →   en HA: `DB1,X____.____`"],
    ["Salida del LOGO que se enciende", "Q____"],
], anchos_cm=[7.5, 9.5], tam=9.5)
E.lista(doc, [
    "**Solo uno: instala** *Siemens S7 PLC* desde el Marketplace. Es una integración, no una tarjeta: hay que "
    "**reiniciar Home Assistant** (*Configuración → Sistema*, arriba a la derecha). **Avisa antes** a tus compañeros "
    "para que guarden su dashboard.",
    "**Cada uno, su LOGO:** *Configuración → Dispositivos y servicios → Añadir integración → S7 PLC*. Tipo de conexión "
    "**Rack/Slot**, la IP de **tu** LOGO, puerto `102`, **rack `0`** y **slot `2`**. Nombre: «LOGO» y tus iniciales.",
    "**Crea la entidad:** abre **S7 PLC** en la barra lateral, elige **tu** LOGO arriba y añade un **interruptor** "
    "(*switch*) con la dirección `DB1,X…` de la tabla, por ejemplo «LOGO ALM salida Q1».",
    "Añade a tu dashboard una tarjeta (vale una de serie) con **tu** interruptor. Púlsalo y "
    "comprueba en tu LOGO que la salida se enciende y se apaga.",
], numerada=True)
E.cajon(doc, "¿POR QUÉ?", "Home Assistant **no escribe en la salida Q** del LOGO: el programa la volvería a poner como "
                          "estaba en el siguiente ciclo. Escribe en un bit de la **memoria V**, y el programa del LOGO lo lee "
                          "con un bloque de **entrada de red (NI)** y enciende la salida. El LOGO sigue mandando.")
E.cajon(doc, "¡OJO!", "El LOGO mueve cosas **reales**: antes de pulsar, mira qué hay conectado a la salida. "
                      "Que salga *Desconectado* antes de crear la primera entidad es normal.")

E.h2(doc, "Paso 9 · Ordena, guarda y comprueba")
E.lista(doc, [
    "Pon las cuatro tarjetas ordenadas, con un título que se entienda, y quita lo que sobre.",
    "Guarda y sal del modo de edición. Prueba otra vez la luz, la persiana y el LOGO.",
    "Haz la captura (Windows + Mayús + S) **antes de irte**.",
], numerada=True)

# ------------------------------------------------------------------ 4
E.h1(doc, "4. Preguntas")
E.parrafo(doc, "Contesta con tus palabras, en frases cortas.", despues=2)
pregunta(doc, 1, "¿Qué `entity_id` usan tus cuatro tarjetas? ¿De qué integración sale la del tiempo? ¿Y la del LOGO?", 3)
pregunta(doc, 2, "¿Por qué Home Assistant escribe en un bit de la memoria V del LOGO y no directamente en la "
                 "salida Q? ¿Qué bloque del programa del LOGO lo lee?", 3)
pregunta(doc, 3, "Solo uno del grupo ha instalado cada tarjeta, pero la habéis usado todos. ¿Por qué? "
                 "¿Y por qué no hacía falta crear la luz ni la persiana otra vez?", 3)
pregunta(doc, 4, "Explica la diferencia entre **dashboard**, **vista** y **tarjeta**. Pon como ejemplo "
                 "lo que has hecho en esta práctica.", 3)
pregunta(doc, 5, "¿Qué diferencia hay entre una tarjeta **de serie** y una del **Marketplace**? "
                 "¿Qué riesgo tiene instalar muchas del Marketplace?", 3)

# ------------------------------------------------------------------ 5
E.h1(doc, "5. Qué tienes que entregar")
E.lista(doc, [
    "**Una captura** de tu dashboard terminado (fuera del modo de edición) en la que se vean: "
    "su nombre (grupo e iniciales), la luz, la persiana, la hora, el tiempo de ahora, la previsión y el interruptor del LOGO.",
    "**Las respuestas** a las cinco preguntas.",
    "Se entrega como te indique el profesor.",
])

E.h2(doc, "Cómo se valora")
E.tabla(doc, ["Criterio", "Bien", "A medias", "No", "Puntos"], [
    ["Dashboard nuevo", "Nuevo, vacío al empezar, «Casa N · iniciales»", "Nuevo pero sin el nombre pedido",
     "Se cambió el que venía o el de otro", "1"],
    ["Instalación", "Tu tarjeta instalada y funcionando para todo el grupo", "Instalada, pero hubo que repetirla",
     "No la instaló", "1"],
    ["Luz", "Slider Button Card: brillo y encendido", "Funciona a medias", "No hay luz", "1,5"],
    ["Persiana", "Enhanced Shutter Card: sube, baja y para", "Funciona a medias", "No hay persiana", "1,5"],
    ["Tiempo y hora", "Clock Weather Card: hora, tiempo de ahora y previsión", "Falta alguna de las tres", "No hay tiempo", "1,5"],
    ["LOGO", "Tu LOGO conectado; tu interruptor enciende y apaga su salida", "Sale en el dashboard pero no actúa", "No hay LOGO", "1,5"],
    ["Acabado", "Ordenado, con títulos, sin tarjetas sobrantes; captura clara",
     "Algo desordenado o la captura no se lee bien", "Sin captura", "1"],
    ["Respuestas", "Las cinco bien explicadas", "Alguna mal o incompleta", "Sin contestar", "1,5"],
], anchos_cm=[3.0, 4.6, 3.9, 3.6, 1.9], negrita_col0=True, centrar_cols=(4,), tam=8.5)
E.nota(doc, "Bien = todos los puntos del criterio · A medias = la mitad · No = 0. Total: 10 puntos. "
            "Lo que no se ve en la captura lo comprueba el profesor en tu pantalla.")


PDF = E.a_pdf(E.guardar(doc, SALIDA))
import capturas_txt
capturas_txt.escribir(doc, "2MT-HA-P1", PDF)
print("OK", SALIDA)
