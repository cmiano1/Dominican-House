# Content for casa.html, "En la casa": the one page the household uses, and the cards printed from it.
# Written Spanish first, for the people who live with the system; the English is there for the project lead.
# Screen texts are pairs (English, Dominican Spanish), as in work_content.py, in the third person in both
# languages: no tú, no usted, no "you". The printed cards are Spanish only, so their texts are plain strings.
# The rule, the valve positions, the filter setup (D1), the measurements (D2), the wall log (D5), the roles
# and the call list follow the approved decisions of Dec 5, 2026. The valve positions mirror CARD in
# work_content.py. Built by casa_build.py.

WORK = 'work.html'

TITLE = ("At the house: the water, Los Mogotes", "En la casa: el agua, Los Mogotes")
DESC = ("What everyone at the house needs to know about the water, and the cards to print.",
        "Lo que todos en la casa deben saber del agua, y las tarjetas para imprimir.")
H1 = ("Water at the house", "El agua en la casa")
LEDE = ("What everyone at the house needs to know, on one page.", "Lo que todos en la casa deben saber, en una sola página.")
LEDE_PRINT = ("The cards to print are at the end.", "Las tarjetas para imprimir están al final.")

# ------------------------------------------------------------------ the rule (effective now)
H_RULE = ("The rule", "La regla")
RULE = ("Nothing from the tap goes in a mouth or an ice tray.", "Nada de la pluma va a la boca ni a la bandeja de hielo.")
UNTIL = ("Until the purifier arrives, drinking, coffee, cooking and ice water come from botellones, or the water is boiled.",
         "Hasta que llegue el purificador, el agua para tomar, el café, cocinar y el hielo sale de botellón, o se hierve.")
TAP_OK = ("Tap water is fine for washing, showers and dishes.", "El agua de la pluma sí sirve para lavar, bañarse y fregar.")
LABELS_SAY = ("The labels at the taps and on the freezer say:", "Los letreros de las plumas y del congelador dicen:")
TAP_LABEL = "NO PARA TOMAR NI PARA HIELO"
FREEZER_LABEL = "HIELO SOLO CON AGUA DE BOTELLÓN"
TAP_LABEL_LINES = ("NO PARA TOMAR", "NI PARA HIELO")
FREEZER_LABEL_LINES = ("HIELO SOLO CON", "AGUA DE BOTELLÓN")
TAP_LABEL_EN = "Not for drinking or for ice"
FREEZER_LABEL_EN = "Ice only from botellón water"
PIC_TAP = ("Tap: no", "Pluma: no")
PIC_ICE = ("Ice tray: no", "Bandeja de hielo: no")
PIC_JUG = ("Botellón: yes", "Botellón: sí")

# ------------------------------------------------------------------ the valves
H_VALVES = ("The valves", "Las llaves")
VALVES_INTRO = ("Three positions for everyday life (normal, stream low, stream muddy) and one for repairs.",
                "Tres posiciones para el día a día (normal, arroyo bajito, arroyo sucio) y una para arreglos.")
VALVES_WHERE = ('All three sit beside the tinaco. <a href="%s#valves">Job 4</a> puts them in.' % WORK,
                'Las tres van al lado del tinaco. Se ponen en el <a href="%s#valves">Trabajo 4</a>.' % WORK)
# what each valve does (the same line goes on its printed tag), and where it is (from Job 4 in work_content.py)
VKEYS = [
    ('V1', ("Fills the tinaco with water from the hill.", "Llena el tinaco con agua de la loma."),
     ("On the pipe that climbs to the float valve.", "Está en el tubo que sube a la boya.")),
    ('V2', ("Takes the hill water straight to the house.", "Pasa el agua de la loma directo a la casa."),
     ("On the hill pipe, between the other two.", "Está en el tubo de la loma, entre las otras dos.")),
    ('V3', ("Takes the tinaco water to the house.", "Pasa el agua del tinaco a la casa."),
     ("On the pipe from the bottom of the tinaco.", "Está en el tubo que sale de abajo del tinaco.")),
]
# (situation, name of the position, V1, V2, V3): o open, c closed, k leave it as it is
POS = [
    (("Normal days", "Días normales"), ("Direct", "Directo"), 'ooc'),
    (("Stream low", "Arroyo bajito"), ("Tinaco", "Tinaco"), 'oco'),
    (("Stream muddy", "Arroyo sucio"), ("Tinaco, not filling", "Tinaco, sin llenar"), 'cco'),
    (("Repairs at the filters or in the house", "Arreglos en los filtros o en la casa"), ("House shut off", "Casa sin agua"), 'kcc'),
]
VSTATE = {'o': ("open", "abierta"), 'c': ("closed", "cerrada"), 'k': ("leave as is", "no se toca")}
WHEN = ("When", "Cuándo")
HANDLE_OPEN = ("Handle along the pipe: open", "Mango a lo largo del tubo: abierta")
HANDLE_SHUT = ("Handle across the pipe: closed", "Mango atravesado: cerrada")
NEVER = ("Never: V2 and V3 open at the same time.", "Nunca: la V2 y la V3 abiertas a la vez.")
CLOSE_FIRST = ("When switching, closing always comes first and opening after.", "Al cambiar, siempre se cierra primero y se abre después.")

# ------------------------------------------------------------------ the filter station (D1)
H_FILTERS = ("The filter station", "Los filtros")
F_FLOW = ("Water runs from right to left: first the brass pre-filter, a screen of about 500 micron, then three housings.",
          "El agua corre de derecha a izquierda: primero el prefiltro de bronce, una malla de unas 500 micras, y después tres vasos.")
F_IN = ("in", "entra")
F_OUT = ("to the house", "a la casa")
# in the order the water meets them, right to left: (pin, name, what it holds)
F_SLOTS = [
    ('', ("Pre-filter", "Prefiltro"), ("brass screen", "malla de bronce")),
    ('1', ("20 micron", "20 micras"), ("sediment", "sedimento")),
    ('2', ("5 micron", "5 micras"), ("sediment", "sedimento")),
    ('3', ("Carbon", "Carbón"), ("taste only", "solo el sabor")),
]
F_WHEN = [
    (("Flow drops:", "Baja el chorro:"), ("the groundskeeper swaps the two sediment cartridges, in housings 1 and 2, using the filter station card.",
                                          "el encargado cambia los dos cartuchos de sedimento, los de los vasos 1 y 2, con la tarjeta de los filtros.")),
    (("Taste or smell comes back:", "Vuelve el mal sabor o el olor:"), ("the carbon cartridge in housing 3 is changed.", "se cambia el cartucho de carbón del vaso 3.")),
    (("After heavy rain:", "Después de un aguacero:"), ("the brass pre-filter is flushed.", "se purga el prefiltro de bronce.")),
]
F_FROM = ('This is the setup from <a href="%s#station">Job 5</a> on.' % WORK, 'Así quedan desde el <a href="%s#station">Trabajo 5</a>.' % WORK)
F_PRICES = ("Spares at Ferretería Ochoa: sediment cartridge, 10 in, RD$78.59 (US$1.27) each, with the micron rating checked at the counter because the listing does not give it; carbon cartridge, 10 in, RD$140.22 (US$2.27).",
            "Repuestos en Ferretería Ochoa: cartucho de sedimento de 10 pulgadas, RD$78.59 (US$1.27) cada uno, y las micras se revisan en el mostrador porque el anuncio no las dice; cartucho de carbón de 10 pulgadas, RD$140.22 (US$2.27).")

# ------------------------------------------------------------------ the purifier (once it arrives)
H_PURIFIER = ("The purifier, once it arrives", "El purificador, cuando llegue")
PUR = [
    (("Every morning:", "Cada mañana:"), ("it is filled.", "se llena.")),
    (("When it slows:", "Cuando se pone lento:"), ("it is backwashed.", "se le hace retrolavado.")),
    (("Muddy days, or a test that fails:", "Días de arroyo sucio, o si una prueba sale mal:"), ("drinking water comes from a botellón.", "se toma de botellón.")),
]
PUR_NEVER = ("Nothing is ever dipped into the clean water container: no glass, no cup, no hand. The water comes out through the spout.",
             "Nunca se mete nada en el envase del agua limpia: ni vaso, ni jarro, ni la mano. El agua sale por la llavita.")

# ------------------------------------------------------------------ who does what (home: work.html#roles)
H_ROLES = ("Who does what", "Quién hace qué")
ROLES = [
    (("Everyone at the house:", "Todos en la casa:"), ("follows the rule, and tells the groundskeeper when the taps go weak or the water looks cloudy.",
                                                      "siguen la regla, y le avisan al encargado si las plumas pierden fuerza o el agua se ve turbia.")),
    (("Groundskeeper:", "El encargado:"), ("looks after the intake and the filters, fills the purifier once it is in, and sends a photo of the wall log every month.",
                                          "cuida la toma y los filtros, llena el purificador cuando esté, y manda la foto del registro de la pared cada mes.")),
    (("Project lead (Chris):", "Quien dirige el proyecto (Chris):"), ("decides and buys the parts, runs the E. coli tests and reads the log.",
                                                                     "decide y compra las piezas, hace las pruebas de E. coli y lee el registro.")),
]
ROLES_LINK = ('<a href="%s#roles">Each role in full, on the work guide</a>' % WORK, '<a href="%s#roles">Lo de cada quien, completo, en la guía de trabajo</a>' % WORK)

# ------------------------------------------------------------------ call Chris (home: work.html#call)
H_CALL = ("Call Chris when...", "Llamar a Chris si...")
CALL = [
    ("The house has no water, or a pipe is leaking.", "La casa se queda sin agua, o un tubo está botando agua."),
    ("The water stays cloudy for more than two days.", "El agua sigue turbia por más de dos días."),
    ("The purifier is still slow after a backwash, once it is installed.", "El purificador sigue lento después del retrolavado, cuando ya esté puesto."),
    ("An E. coli test comes out positive.", "Una prueba de E. coli sale positiva."),
    ("A step on the valve card is unclear, or V2 and V3 end up open at the same time.", "Un paso de la tarjeta de las llaves no está claro, o la V2 y la V3 quedan abiertas a la vez."),
    ("The tinaco overflows or stops filling.", "El tinaco bota agua por el rebose o deja de llenarse."),
]

# ------------------------------------------------------------------ printing
H_PRINT = ("Cards to print", "Tarjetas para imprimir")
PRINT_P = ('They always print in Spanish, on US Letter paper, which the DR calls <i lang="es">tamaño carta</i>. The dashed lines are for cutting. In a plastic sleeve or laminated, they last longer.',
           "Siempre salen en español, en papel tamaño carta. Las líneas de puntos son para cortar. En un forro plástico o plastificadas duran más.")
PRINT_WHAT = ("What gets printed", "Qué se imprime")
# (key, name, detail, checked by default). The purifier card waits for the purifier.
PRINTS = [
    ('tap', ("Tap labels", "Letreros para las plumas"), ("8 per page", "8 por hoja"), True),
    ('ice', ("Freezer label", "Letrero para el congelador"), ("2 per page", "2 por hoja"), True),
    ('tag', ("Valve tags V1, V2 and V3", "Etiquetas de las llaves V1, V2 y V3"), ("three sets on one page", "tres juegos en una hoja"), True),
    ('vcard', ("Valve card", "Tarjeta de las llaves"), ("half page", "media hoja"), True),
    ('fcard', ("Filter station card", "Tarjeta de los filtros"), ("half page", "media hoja"), True),
    ('pcard', ("Purifier card", "Tarjeta del purificador"), ("half page, for when the purifier arrives", "media hoja, para cuando llegue el purificador"), False),
    ('ccard', ("Call Chris card", "Tarjeta de llamar a Chris"), ("half page", "media hoja"), True),
    ('log', ("Wall log", "Registro de la pared"), ("full page, by the filters", "hoja completa, junto a los filtros"), True),
]
PRINT_BTN = ("Print the cards", "Imprimir las tarjetas")
PRINT_NONE = ("Nothing is ticked yet.", "No hay nada marcado.")
PRINT_TIP = ("Before they go up, someone at the house reads each card aloud.", "Antes de pegarlas, alguien de la casa lee cada tarjeta en voz alta.")

# ------------------------------------------------------------------ the printed cards (Spanish only)
P_TAG_LINES = {k: does[1] for k, does, where in VKEYS}
P_VCARD = dict(
    title="Las llaves del tinaco",
    sub=VALVES_INTRO[1],
    when="Cuándo",
    handle_open=HANDLE_OPEN[1] + '.', handle_shut=HANDLE_SHUT[1] + '.',
    never="NUNCA: la V2 y la V3 abiertas a la vez.",
    close_first="Al cambiar, siempre se cierra primero y se abre después.",
)
P_FCARD = dict(
    title="Los filtros",
    flow="El agua corre de derecha a izquierda.",
    when="Cuando baja el chorro, el encargado cambia los dos cartuchos de sedimento:",
    steps=[
        "Se cierran la V2 y la V3, y se abre una pluma para soltar la presión.",
        "Vaso 1: se pone un cartucho nuevo de 20 micras.",
        "Vaso 2: se pone uno nuevo de 5 micras.",
        "La goma de cada vaso se limpia y se moja, y el vaso se enrosca a mano.",
        "Las llaves vuelven a como estaban, y se mira que los vasos no goteen.",
        "Se apunta en el registro de la pared.",
    ],
    carbon="Carbón (vaso 3): solo cuando vuelve el mal sabor o el olor.",
    rain="Después de un aguacero: se purga el prefiltro de bronce.",
)
P_PCARD = dict(
    title="El purificador",
    lines=[(a[1], b[1]) for a, b in PUR[:3]],
    never=PUR_NEVER[1],
    slow="Si sigue lento después del retrolavado: se llama a Chris.",
)
P_CCARD = dict(title="Llamar a Chris si...", items=[es for en, es in CALL], phone="WhatsApp de Chris:")
P_LOG = dict(
    title="Registro del agua",
    year="Año:",
    how="Se llena una vez al mes. Después se le toma una foto a esta hoja y se manda al grupo de WhatsApp de la familia.",
    flow="Chorro de la pluma de la cocina", flow_unit="segundos por galón", direct="Modo directo", tank="Modo tinaco",
    gauge="Manómetro", gauge_unit="libras", closed="Plumas cerradas", two="Dos abiertas",
    pool="Foto del charco", carts="Cartuchos cambiados", notes="Notas", sent="Enviado por WhatsApp",
    rows=12,
    foot=["Chorro: se llena un galón en la pluma de la cocina abierta toda y se cuentan los segundos, en modo directo y en modo tinaco. Galones por minuto = 60 ÷ segundos.",
          "Manómetro, el que está antes de los filtros, cuando ya esté puesto: una lectura con todas las plumas cerradas y otra con dos abiertas."],
)
