#!/usr/bin/env python3
"""Genera la Práctica 1 de Home Assistant (alumnado): 2MT-HA-P1.docx y .pdf.

Uso:  python3 gen_p1.py
Datos: /home/claude/material-ha/_trabajo/ficha-comun.md (fuente única).
"""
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
    "Tu dashboard: luz, persiana y tiempo",
    titulo_corto="Práctica 1 · Luz, persiana y tiempo",
)

E.parrafo(doc, "**Grupo:** ______     **Nombre:** ______________________________________________", alineacion="izquierda", despues=4)

# ------------------------------------------------------------------ 1
E.h1(doc, "1. Qué vas a hacer")
E.parrafo(doc, "Vas a crear en tu Home Assistant un **dashboard nuevo** con **tres cosas**: una **luz**, una "
               "**persiana** y **el tiempo con la hora**. Cada una con una tarjeta que **no viene de serie**: "
               "se instala desde el **Marketplace** de Home Assistant (la tienda de añadidos de la comunidad, lo que "
               "antes se llamaba HACS). **Cada uno del grupo hace su propio dashboard**, a la vez, y todos hacéis lo mismo.")
E.parrafo(doc, "**Qué vas a aprender:**", despues=0, juntos=True)
E.lista(doc, [
    "Crear un dashboard nuevo sin estropear el que ya viene hecho.",
    "Instalar una tarjeta del Marketplace y usarla.",
    "Añadir tarjetas, cambiar sus opciones y saber qué entidad usa cada una.",
    "Repartir el trabajo en un Home Assistant compartido sin pisaros.",
])

# ------------------------------------------------------------------ 2
E.h1(doc, "2. Qué necesitas y normas")
E.lista(doc, [
    "Un ordenador del aula con navegador.",
    "La dirección de tu grupo (`http://10.202.51.8N`, donde N es tu número de grupo: el grupo 3 "
    "entra en `http://10.202.51.83`) y tu usuario (`userN`). Lo tienes en la hoja **«Tu Home Assistant»**.",
])
E.cajon(doc, "¡OJO!", [
    "Normas de esta práctica:",
    "- **Sin inteligencia artificial.** No uses ChatGPT, Copilot ni ningún otro asistente de IA. "
    "Sí puedes usar la ayuda oficial de HA (home-assistant.io), la página de cada tarjeta, tus apuntes y preguntar al profesor.",
    "- **Cada uno, su dashboard.** Editad solo el vuestro: si dos cambian el mismo dashboard a la vez, "
    "lo que guarda uno puede borrar lo del otro.",
    "- **Del Marketplace se instala solo lo de la tabla**, y cada cosa **una sola vez** por grupo.",
    "- **No cambies la ubicación de la casa** ni las cuentas de usuario, y no toques Mosquitto ni la integración MQTT.",
    "- **El reset lo borra todo**, también lo instalado. Cuando el profesor hace el reset —normalmente entre "
    "clases—, tu VM vuelve a la instantánea `limpio`: haz la captura **antes de irte**.",
])

# ------------------------------------------------------------------ 3
E.h1(doc, "3. Paso a paso")
E.parrafo(doc, "Cada paso te dice qué tienes que conseguir y dónde mirar. Cómo se hace exactamente lo "
               "tienes que encontrar tú: prueba, mira las opciones y fíjate en lo que cambia.")

E.h2(doc, "Paso 1 · Repartid el trabajo")
E.parrafo(doc, "Lo que se instala del Marketplace vale para **todo el Home Assistant**: lo instala uno y lo usáis "
               "todos. Poneos de acuerdo: **cada uno instala una tarjeta** (en los grupos de dos, uno instala dos). "
               "Para no mover todos lo mismo a la vez, **cada uno usa su luz y su persiana**:")
E.tabla(doc, ["", "Instala", "Para", "Su luz", "Su persiana", "Nombre"], [
    ["**A**", "**Slider Button Card**", "la luz", "`light.tira_rgb`", "`cover.p_cocina`", ""],
    ["**B**", "**Enhanced Shutter Card**", "la persiana", "`light.luz_salon_cajon`", "`cover.p_hab1`", ""],
    ["**C**", "**Clock Weather Card**", "el tiempo y la hora", "`light.luz_escaleras1`", "`cover.p_pc`", ""],
], anchos_cm=[0.9, 4.2, 2.9, 3.9, 3.1, 2.0], tam=9)
E.nota(doc, "Escribid vuestro nombre en la última columna. En los grupos de dos, el C instala la suya el A o el B.")

E.h2(doc, "Paso 2 · Instala tu tarjeta")
E.lista(doc, [
    "Entra en tu HA y ve a **Ajustes → Marketplace**. La primera vez sale un aviso: léelo y acéptalo.",
    "Busca **tu** tarjeta (la de la tabla), abre su página y fíjate en quién la hace y cuántos la usan.",
    "Pulsa **Instalar**. Cuando acabe, recarga el navegador y **avisa a tus compañeros** para que recarguen también.",
], numerada=True)
E.hueco_captura(doc, "Ajustes → Marketplace, con la página de una tarjeta y el botón Instalar", alto_cm=2.4)
E.cajon(doc, "¿POR QUÉ?", "¿Por qué no instalamos todo lo que nos guste? Cada añadido lo hace una persona de la "
                          "comunidad, no Home Assistant: puede fallar al actualizar o dejar de mantenerse. En una "
                          "casa de verdad se instala **lo justo** y de autores con muchos usuarios.")

E.h2(doc, "Paso 3 · ¿Tienes ya una entidad del tiempo?")
E.parrafo(doc, "Para enseñar el tiempo, HA necesita una **entidad del tiempo** (`weather.…`). Ese dato lo da la "
               "integración **Met.no** (el instituto meteorológico de Noruega, gratis y sin registrarse).")
E.lista(doc, [
    "Mira en **Ajustes → Dispositivos y servicios** si ya está Met.no (es **común al grupo**).",
    "**Si ya está:** busca qué entidad `weather.…` ha creado y apunta su `entity_id` (pregunta 1).",
    "**Si no está:** que la añada **solo uno** del grupo (si no, sale repetida), desde esa misma pantalla, "
    "con el botón para añadir una integración. Deja la ubicación que te propone.",
], numerada=True)

E.h2(doc, "Paso 4 · Crea tu dashboard")
E.parrafo(doc, "Los dashboards se crean desde **Ajustes** (en el menú puede salir como *Paneles de control*). "
               "Crea uno **vacío, desde cero** y ponle de nombre **«Casa N · tus iniciales»**, con tu número "
               "de grupo (por ejemplo, «Casa 3 · ALM»). Haz que salga en la barra lateral.")

E.h2(doc, "Paso 5 · La luz")
E.parrafo(doc, "Añade una tarjeta **Slider Button Card** con **tu** luz. Toda la tarjeta es un deslizador: "
               "comprueba que al arrastrar cambia el brillo y que al pulsar el icono se enciende y se apaga.")
E.cajon(doc, "PISTA", "Si al añadir una tarjeta no sale la del Marketplace, recarga el navegador (Ctrl + F5): "
                      "el navegador guarda la lista antigua.")

E.h2(doc, "Paso 6 · La persiana")
E.parrafo(doc, "Añade una tarjeta **Enhanced Shutter Card** con **tu** persiana. Dibuja la ventana y la persiana: "
               "súbela, bájala, párala a mitad y llévala a una posición tocando el dibujo. Mira si el dibujo y el "
               "estado de la persiana (abierta, cerrada, en %) coinciden.")

E.h2(doc, "Paso 7 · El tiempo y la hora")
E.parrafo(doc, "Añade una tarjeta **Clock Weather Card** con tu entidad `weather.…`. Tiene que enseñar la hora, "
               "el tiempo de ahora y la **previsión de los próximos días**. Revisa **todas** sus opciones.")
E.cajon(doc, "EN EL TALLER", "**Si te sobra tiempo:** consigue que la hora salga **con segundos** (busca el "
        "formato de la hora en las opciones), o añade la tarjeta de serie *Tiempo* y compara las dos.")

E.h2(doc, "Paso 8 · Ordena, guarda y comprueba")
E.lista(doc, [
    "Pon las tres tarjetas ordenadas, con un título que se entienda, y quita lo que sobre.",
    "Guarda y sal del modo de edición. Prueba otra vez la luz y la persiana.",
    "Haz la captura (Windows + Mayús + S) **antes de irte**.",
], numerada=True)

# ------------------------------------------------------------------ 4
E.h1(doc, "4. Preguntas")
E.parrafo(doc, "Contesta con tus palabras, en frases cortas.", despues=2)
pregunta(doc, 1, "¿Qué `entity_id` usan tus tres tarjetas? ¿De qué integración sale la del tiempo?", 3)
pregunta(doc, 2, "No has escrito las coordenadas del instituto en ningún sitio. ¿De dónde saca HA "
                 "la ubicación para el tiempo?", 2)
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
    "su nombre (grupo e iniciales), tu luz, tu persiana, la hora, el tiempo de ahora y la previsión.",
    "**Las respuestas** a las cinco preguntas.",
    "Se entrega como te indique el profesor.",
])

E.h2(doc, "Cómo se valora")
E.tabla(doc, ["Criterio", "Bien", "A medias", "No", "Puntos"], [
    ["Dashboard nuevo", "Nuevo, vacío al empezar, «Casa N · iniciales»", "Nuevo pero sin el nombre pedido",
     "Se cambió el que venía o el de otro", "1"],
    ["Instalación", "Tu tarjeta instalada y funcionando para todo el grupo", "Instalada, pero hubo que repetirla",
     "No la instaló", "1"],
    ["Luz", "Slider Button Card con tu luz: brillo y encendido", "Funciona a medias", "No hay luz", "1,5"],
    ["Persiana", "Enhanced Shutter Card con tu persiana: sube, baja y para", "Funciona a medias", "No hay persiana", "1,5"],
    ["Tiempo y hora", "Clock Weather Card: hora, tiempo de ahora y previsión", "Falta alguna de las tres", "No hay tiempo", "1,5"],
    ["Acabado", "Ordenado, con títulos, sin tarjetas sobrantes; captura clara",
     "Algo desordenado o la captura no se lee bien", "Sin captura", "1,5"],
    ["Respuestas", "Las cinco bien explicadas", "Alguna mal o incompleta", "Sin contestar", "2"],
], anchos_cm=[3.0, 4.6, 3.9, 3.6, 1.9], negrita_col0=True, centrar_cols=(4,), tam=8.5)
E.nota(doc, "Bien = todos los puntos del criterio · A medias = la mitad · No = 0. Total: 10 puntos. "
            "Lo que no se ve en la captura lo comprueba el profesor en tu pantalla.")


PDF = E.a_pdf(E.guardar(doc, SALIDA))
import capturas_txt
capturas_txt.escribir(doc, "2MT-HA-P1", PDF)
print("OK", SALIDA)
