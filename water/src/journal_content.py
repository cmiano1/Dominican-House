# Content for journal.html, "Journal" / "Diario": the story of the water work, day by day, for the people the
# project lead shares progress with. The plan page explains the why, the work guide the how, En la casa serves the
# household; this page tells what happened. Built by journal_build.py, which also reads STATUS, JOBS and LOG from
# site_data.py (job states, the next step, any log day that has no card here) and the job names from work_content.py.
#
# Every text is a pair (English, Dominican Spanish), in the third person in both: no "you", no tú, no usted, and never
# an em dash. US units first, metric in brackets. Only facts the project lead stated, or our own records (plans, maps,
# the website) described as work done.
#
# To add a work day (water/src/README.md has the full recipe):
#   1. its photos into water/journal/:  python3 water/src/journal_build.py --add-photo PHOTO.jpg dec9_valve
#      (upright, 800 px, under about 150 KB, EXIF and GPS stripped; no identifiable faces)
#   2. a new dict at the top of DAYS (newest first); a walk tracked with GPS also goes in WALKS
#   3. what turned up in PROBLEMS, what got done in DONE_MORE or TODO_MORE, and NEXT when the next trip changes
#   4. python3 water/src/build_all.py

TITLE = ("Water journal, Los Mogotes", "Diario del agua, Los Mogotes")
H1 = ("Journal: fixing the water, day by day", "Diario: el arreglo del agua, día por día")
LEDE = ("The story of the work on the water of the farm house: what was needed, what got done, what turned up along the way and what comes next, with the photos and the numbers.",
        "La historia del trabajo en el agua de la casa de la finca: lo que hacía falta, lo que se hizo, lo que se fue encontrando y lo que viene, con las fotos y los números.")
LATEST = ("Latest entry:", "Última entrada:")
GLANCE = ("At a glance", "De un vistazo")

# ------------------------------------------------------------------ the numbers
# Walks up the hill tracked with GPS in SW Maps: minutes the GPS recorded, first fix to last (as in the data pack's
# stats.json; this includes some time around the house before setting off and after getting back), the photos saved with
# their places, videos (for a single one, video_s its length in seconds and video_of what it shows), and the stops where
# work was done (minutes, what, and True when the minutes are approximate). The rest of the time is the walk itself and
# the time around the house. Photos sent in chat that are copies of SW Maps photos are not counted again.
WALKS = {
    '2026-12-04': dict(minutes=130, photos=19, videos=0,
                       stops=[(28, ("at the leak", "en el bote")), (24, ("at the intake", "en la toma"))]),
    '2026-12-05': dict(minutes=113, photos=33, videos=1, video_s=26, video_of=("of the broken valve", "de la llave rota"),
                       stops=[(20, ("at the stub and the intake", "en el tubito y la toma"), True), (3, ("at the broken valve", "en la llave rota"))]),
}
STORE_TRIPS = ['2026-12-02', '2026-12-03']
# The walk from the house to the intake and back, built from the known stops (raw GPS sums run high under the trees)
ROUND_TRIP = (("about 0.8 mile", "unas 0.8 millas"), ("1.2 to 1.3 km", "1.2 a 1.3 km"))

# ------------------------------------------------------------------ found along the way
# Problems that were not on the list at the start. status: 'fixed' (with the date 'on'), 'next' or 'watch'.
# leak=True counts it in "leaks closed" once it is fixed. 'short' names it in the stat tiles. 'added' names the work it
# added to the plan, listed under "Needed".
PROBLEMS = [
    dict(found='2026-12-01', leak=True, status='fixed', on='2026-12-04',
         what=("The leak on the slope", "El bote en la loma"), short=("the hole", "el hoyo"),
         how=("A jet from a hole in the small pipe. Cut out and coupled.", "Un chorro por un hoyo en el tubo chiquito. Se cortó y se empató con coplings.")),
    dict(found='2026-12-04', leak=True, status='fixed', on='2026-12-05', added=("Close the open side stub", "Cerrar el tubito abierto"),
         what=("The open side stub at the stream crossing", "El tubito abierto en el cruce del arroyo"), short=("the stub", "el tubito"),
         how=("It let water out all day. Plugged with a branch, then closed with a small valve.", "Botaba agua todo el día. Se le metió una rama, y después se cerró con una llavecita.")),
    dict(found='2026-12-04', status='watch',
         what=("An older black tape wrap on the 1 1/2 in pipe", "Un forro viejo de cinta negra en el tubo de pulgada y media"),
         how=("There since before this work, with no joint under it: probably a crack someone patched. It gets a look for drips on every trip up. A new piece of pipe with two couplings would fix it for good.", "Ya estaba desde antes, y no tiene una unión debajo: lo más seguro es una rajadura que alguien remendó. Se le echa un ojo por si gotea en cada subida. Un pedazo de tubo nuevo con dos coplings lo resolvería para siempre.")),
    dict(found='2026-12-05', leak=True, status='next', added=("Replace the broken valve on the slope", "Cambiar la llave rota de la ladera"),
         what=("A broken valve on the open slope, taped and still spraying", "Una llave rota en la ladera, forrada con cinta y todavía botando agua"),
         how=("On the main line. A new valve goes in its place: the next job.", "Está en la línea principal. Se le pone una llave nueva: es el próximo trabajo.")),
    dict(found='2026-12-05', status='watch',
         what=("Pipe showing above ground on the slope", "Tubo por encima de la tierra en la ladera"),
         how=("Mostly buried, but it pokes out in several spots. Four were photographed, to keep track.", "Casi todo está enterrado, pero se asoma en varios puntos. Se les tomaron fotos a cuatro, para darle seguimiento.")),
]

# ------------------------------------------------------------------ needed, done, still to do
NEEDED_LEDE = ("Phase 1, the stopgap: five jobs that take the water from leaking and unstored to sealed, screened and stored.",
               "La fase 1, el arreglo provisional: cinco trabajos que llevan el agua de botarse y no guardarse a quedar sellada, filtrada y con reserva.")
# what each job is for, by job id (the names come from the work guide)
NEEDED_WHY = {
    'leak': ("Stop the water lost on the hill.", "Parar el agua que se pierde en la loma."),
    'intake': ("Keep leaves and sand out, and keep collecting when the stream is low.", "Que no entren hojas ni arena, y que siga cogiendo agua con el arroyo bajito."),
    'tinaco': ("Repair the tank, so the house has stored water.", "Arreglar el tinaco, para que la casa tenga agua guardada."),
    'valves': ("Set the tank beside the line, with three valves to choose where the water comes from.", "Poner el tinaco al lado de la línea, con tres llaves para escoger de dónde viene el agua."),
    'test': ("Measure, and teach everyone the valve positions.", "Medir, y enseñarles a todos las posiciones de las llaves."),
}
NEEDED_RULE = ("And one house rule, in force now: tap water is not for drinking or for ice.",
               "Y una regla de la casa, desde ya: el agua de la pluma no es para tomar ni para hielo.")
NEEDED_ADDED = ("Added along the way:", "Se añadió en el camino:")
# also done, besides the jobs: (date, text), newest first
DONE_MORE = [
    ('2026-12-05', ("The open side stub, closed with a small valve.", "El tubito abierto, cerrado con una llavecita.")),
    ('2026-12-05', ("This website reviewed and improved: shorter pages, the En la casa page with cards to print, offline use.", "Esta página web, revisada y mejorada: páginas más cortas, la página En la casa con tarjetas para imprimir, y uso sin internet.")),
    ('2026-12-02', ("The system mapped from photo GPS and terrain data. GitHub chosen for the project website.", "El sistema en un mapa, con el GPS de las fotos y los datos del terreno. GitHub escogido para la página web del proyecto.")),
    ('2026-11-29', ("New filters in the filter station.", "Filtros nuevos en la estación de filtros.")),
]
# also still to do, besides the jobs: (text, link). The link is a page address, a tuple of work guide anchors (the
# first one the built guide has is used), or None.
TODO_MORE = [
    (("The pressure gauge: buy it and mount it before the filters.", "El manómetro: comprarlo y montarlo antes de los filtros."), ('test-s3', 'test')),
    (("Print and post the En la casa cards.", "Imprimir y pegar las tarjetas de En la casa."), 'casa.html#imprimir'),
    (("A photo and a dry-finger check at the Dec 4 repair, and a dry finger at the new stub valve.", "Una foto y la revisión con el dedo seco en el arreglo del 4 de dic., y el dedo seco en la llavecita nueva del tubito."), ('leak',)),
]

# ------------------------------------------------------------------ what's next
# The next trip up, as planned on as_of. While STATUS in site_data.py is not newer than as_of, this is what the
# page shows as next; once STATUS moves on, its 'next' line takes over and these steps are left out.
# link: an anchor on the work guide; if the built work.html has no such anchor, the job's own page is used.
NEXT = dict(
    as_of='2026-12-05',
    when=("next trip up", "próxima subida"),
    lead=("Replace the broken valve on the slope: part 2 of Job 1.", "Cambiar la llave rota de la ladera: la segunda parte del Trabajo 1."),
    steps=[
        ("The pipe beside it is measured first, with a tape wrapped around it: it may be 3/4 in, not 1 in.",
         "Primero se mide el tubo de al lado, con una cinta enrollada alrededor: puede ser de 3/4 y no de 1 pulgada."),
        ("A new valve and two couplings of that size are bought.",
         "Se compran una llave nueva y dos coplings de esa medida."),
        ("The water goes off at the blue-lever valve by the intake. The old valve is cut out, the new one glued in, and the glue rests, overnight if the house can wait.",
         "Se corta el agua en la llave de palanca azul junto a la toma. Se corta la llave vieja, se pega la nueva y el pegamento descansa, de un día para otro si la casa puede esperar."),
        ("On the same trip: a photo and a dry finger at the Dec 4 repair and at the stub valve, and a look at the older tape wrap.",
         "En la misma subida: una foto y el dedo seco en el arreglo del 4 de dic. y en la llavecita del tubito, y una mirada al forro viejo de cinta."),
        ("Then the same bucket test at the same tap, to compare with the 0.45 gal (1.7 L) a minute of Dec 5.",
         "Después, la misma prueba de la cubeta en la misma pluma, para compararla con los 0.45 galones (1.7 L) por minuto del 5 de dic."),
    ],
    link=('hillvalve', 'leak', ("The steps: Job 1, part 2", "Los pasos: Trabajo 1, parte 2")),
)
AFTER = ("After that, the rest of phase 1, in order:", "Después, lo que queda de la fase 1, en orden:")

KEPT = ("How this journal is kept: after each work day, a new card is added with the notes, photos and GPS track of the day. The job states and the list of what is left come from the same data as the work guide, so the two pages agree.",
        "Cómo se lleva este diario: después de cada día de trabajo se añade una tarjeta nueva, con las notas, las fotos y el recorrido de GPS del día. El estado de los trabajos y la lista de lo que falta salen de los mismos datos que la guía de trabajo, así que las dos páginas dicen lo mismo.")

# ------------------------------------------------------------------ the days, newest first
# date     'YYYY-MM-DD', or a tuple of days that go together
# title    a short title; story: a few plain sentences
# found    "Found" callouts; done: "Done" ticks
# chips    data chips: (value, label) pairs, after the walk's own (time tracked, photos, videos from WALKS)
# map      a picture under water/: 'journal/route_dec5' means journal/route_dec5.jpg, with journal/route_dec5_es.jpg in
#          Spanish when it exists; a map that is not there yet is left out. Or a tuple (English file, Spanish file).
# photos   2 to 6: (file under water/, caption, line under it, options). Options: wide=True spans two columns;
#          pos='50% 30%' moves the crop of the square tile.
DAYS = [
    dict(date='2026-12-05',
         title=("A valve for the stub, and a broken valve on the slope", "Una llavecita para el tubito, y una llave rota en la ladera"),
         story=[
             ("Back up to the stream, with the GPS on again. At the crossing, the open side stub turned out to be the branch of a wye on the main pipe. A reducer, a short piece of thin pipe and a small glue-on ball valve went into it, in place of the cap that was planned.",
              "Otra vez arriba al arroyo, con el GPS prendido. En el cruce, el tubito abierto resultó ser el ramal de una Y del tubo principal. Se le metieron una reducción, un pedacito de tubo fino y una llavecita de bola de las de pegar, en vez del tapón que se tenía pensado."),
             ("The valve opened and closed without trouble and was left closed. Black zip ties strap it to the main pipe, so the push of the water cannot work it loose.",
              "La llavecita abrió y cerró sin problema y se dejó cerrada. Unos tie wraps negros la amarran al tubo principal, para que la fuerza del agua no la afloje."),
             ("On the way back, a search for a valve known to be on one of the hills found it broken. Someone had wrapped it in tape before, and it was still spraying, with a wide muddy patch around it. It sits on the main line on the open slope, about 435 ft (133 m) from the porch.",
              "De regreso, se buscó una llave que se sabía que estaba en una de las lomas, y apareció rota. Alguien la había forrado con cinta, y seguía botando agua, con un lodazal ancho alrededor. Está en la línea principal, en la ladera abierta, a unos 435 pies (133 m) de la galería."),
             ("Back at the house, the first bucket test, at the tap on the back patio, with the water coming straight from the hill through the filters (the tinaco is offline) and every other tap closed. The tap gave a full stream for 2 or 3 seconds, then a thin, steady one. After about 10 minutes the 5 gallon bucket held about 10 1/2 to 11 in (27 to 28 cm) of water, some 4 1/4 gal (16 L): roughly 0.45 gal (1.7 L) a minute. Afterward the filters were bypassed, as is done whenever the house needs pressure: with them in line, the water is almost too weak to use.",
              "De vuelta en la casa, la primera prueba de la cubeta, en la pluma de la galería de atrás, con el agua llegando directo de la loma por los filtros (el tinaco está fuera de servicio) y las demás plumas cerradas. La pluma dio un chorro completo por 2 o 3 segundos, y después uno finito y parejo. A los 10 minutos más o menos, la cubeta de 5 galones tenía de 10 1/2 a 11 pulgadas (27 a 28 cm) de agua, unos 4 1/4 galones (16 L): más o menos 0.45 galones (1.7 L) por minuto. Después se les hizo bypass a los filtros, como se hace cuando en la casa hace falta presión: con ellos, el agua sale tan floja que casi no se puede usar."),
         ],
         found=[
             ("A broken valve on the open slope, taped and still spraying. Replacing it is the next job.",
              "Una llave rota en la ladera abierta, forrada con cinta y todavía botando agua. Cambiarla es el próximo trabajo."),
             ("Coming over the hill, the pipe is mostly buried, but it pokes out in several spots. Four were photographed.",
              "Bajando la loma, el tubo está casi todo enterrado, pero se asoma en varios puntos. Se les tomaron fotos a cuatro."),
         ],
         done=[
             ("The open side stub closed with a small valve. Two leaks closed in two days.",
              "El tubito abierto quedó cerrado con una llavecita. Dos botes cerrados en dos días."),
             ("The website reviewed and improved: shorter pages, the En la casa page with cards to print, and offline use.",
              "La página web se revisó y se mejoró: páginas más cortas, la página En la casa con tarjetas para imprimir, y uso sin internet."),
         ],
         chips=[(("7 in (18 cm)", "7 pulg. (18 cm)"), ("of water at the intake", "de agua en la toma")),
                (("about 435 ft (133 m)", "unos 435 pies (133 m)"), ("from the porch to the broken valve, in a straight line", "de la galería a la llave rota, en línea recta")),
                (("0.45 gal (1.7 L)", "0.45 gal (1.7 L)"), ("a minute at the back patio tap, first bucket test", "por minuto en la pluma de la galería de atrás, primera prueba de la cubeta"))],
         map='journal/route_dec5',
         photos=[
             ('journal/dec5_stub_before.jpg', ("Before: the open branch of the wye", "Antes: el ramal abierto de la Y"),
              ("Dec 5, 2026. The tape across the open socket: about 4 in (10 cm) outside, the size of a 3 in fitting.", "5 de dic. de 2026. La cinta atravesada en la boca abierta: como 4 pulgadas (10 cm) por fuera, el tamaño de una pieza de 3 pulgadas."), {}),
             ('site/stubvalve.jpg', ("After: the small valve, closed", "Después: la llavecita, cerrada"),
              ("Dec 5, 2026. Handle across the pipe: closed. Black zip ties strap the stub to the main pipe.", "5 de dic. de 2026. El mango atravesado: cerrada. Unos tie wraps negros amarran el tubito al tubo principal."), {}),
             ('journal/dec5_depth.jpg', ("About 7 in (18 cm) of water at the intake", "Como 7 pulgadas (18 cm) de agua en la toma"),
              ("The tape standing in the pool, beside the inlet pipe meshed on Dec 4.", "La cinta parada en el charco, al lado del tubo de la toma, con la malla del 4 de dic."), dict(pos='50% 60%')),
             ('journal/dec5_pipe_showing.jpg', ("Pipe showing in the grass", "El tubo asomado en la yerba"),
              ("One of the spots where it pokes out, coming over the hill.", "Uno de los puntos donde se asoma, bajando la loma."), {}),
             ('journal/dec5_bucket_test.jpg', ("The bucket test at the house", "La prueba de la cubeta en la casa"),
              ("Dec 5, 2026, evening. After 2 or 3 seconds of full stream, this thin one ran for 10 minutes.", "5 de dic. de 2026, en la tarde. Después de 2 o 3 segundos de chorro completo, este chorrito siguió por 10 minutos."), {}),
             ('journal/dec5_broken_valve.jpg', ("The broken valve, still spraying", "La llave rota, todavía botando agua"),
              ("From the short video. The black tape is an earlier repair by someone else.", "Del videíto. La cinta negra es un arreglo de antes, que hizo otra persona."), dict(pos='50% 35%')),
         ]),
    dict(date='2026-12-04',
         title=("The leak repaired, the intake screened", "Se arregla el bote y la toma queda con malla"),
         story=[
             ("The first walk tracked with GPS. The water was shut off at the blue-lever valve by the intake, and stayed off for about an hour.",
              "La primera subida grabada con GPS. El agua se cortó en la llave de palanca azul junto a la toma, y estuvo cortada como una hora."),
             ("At the leak, the hole was about 1/2 in (12 mm) across, on top of 1 in pipe. The damaged piece was cut out and a new one glued in with two couplings. It no longer leaks, and the water reaches the house.",
              "En el bote, el hoyo tenía como 1/2 pulgada (12 mm) de ancho, arriba de un tubo de 1 pulgada. Se cortó el pedazo dañado y se pegó uno nuevo con dos coplings. Ya no bota agua, y el agua llega a la casa."),
             ("Up at the intake, the drilled inlet pipe got its mesh and its cap, held with three black zip ties. After the rain, the pool held water and the stream was running.",
              "Arriba en la toma, el tubo con hoyos recibió su malla y su tapón, amarrados con tres tie wraps negros. Después de la lluvia, el charco tenía agua y el arroyo estaba corriendo."),
         ],
         found=[
             ("An open side stub at the stream crossing, letting water out. A branch was jammed into it for the time being.",
              "Un tubito abierto en el cruce del arroyo, botando agua. Por el momento se le metió una rama a presión."),
             ("An older black tape wrap on the 1 1/2 in pipe, there since before this work.",
              "Un forro viejo de cinta negra en el tubo de pulgada y media, que ya estaba desde antes."),
         ],
         done=[
             ("Job 1, the leak: repaired.", "Trabajo 1, el bote de agua: arreglado."),
             ("Job 2, the intake: mesh and cap on the inlet pipe.", "Trabajo 2, la toma: malla y tapón en el tubo de la toma."),
         ],
         chips=[(("about 1 h", "como 1 h"), ("with the water off", "sin agua")),
                (("1/2 in (12 mm)", "1/2 pulg. (12 mm)"), ("hole in the 1 in pipe", "hoyo en el tubo de 1 pulgada"))],
         map='journal/route_dec4',
         photos=[
             ('journal/dec4_leak.jpg', ("The leak, before the repair", "El bote, antes del arreglo"),
              ("Dec 4, 2026. The jet from the hole, on the slope in the woods.", "4 de dic. de 2026. El chorro que salía del hoyo, en la loma, dentro del monte."), dict(pos='50% 40%')),
             ('site/hole.jpg', ("The hole, measured", "El hoyo, medido"),
              ("About 1/2 in (12 mm) across, on top of the 1 in pipe.", "Como 1/2 pulgada (12 mm) de ancho, arriba del tubo de 1 pulgada."), dict(pos='40% 50%')),
             ('site/mesh.jpg', ("The inlet pipe, meshed and capped", "El tubo de la toma, con malla y tapón"),
              ("Held with three black zip ties, in the running stream.", "Amarrado con tres tie wraps negros, con el arroyo corriendo."), {}),
             ('site/stub.jpg', ("Found: the open side stub", "Se encontró: el tubito abierto"),
              ("It steps down through reducers to a thin open tube.", "Se va achicando con reducciones hasta un tubito abierto."), {}),
         ]),
    dict(date=('2026-12-02', '2026-12-03'),
         title=("A plan, a map and the store", "Un plan, un mapa y la ferretería"),
         story=[
             ("The goal was set: document the system as it is now, then make practical fixes, nothing pie in the sky.",
              "Se fijó la meta: dejar documentado el sistema como está hoy, y después hacer arreglos prácticos, nada de castillos en el aire."),
             ("The system was mapped from photo GPS and terrain data, and GitHub was chosen to hold the project website.",
              "Se hizo el mapa del sistema con el GPS de las fotos y los datos del terreno, y se escogió GitHub para la página web del proyecto."),
             ("Then came trips to the ferretería with the groundskeeper, for the leak, intake and tinaco parts. A Brown pressure gauge was seen at the store but not bought: it had no hose adapter.",
              "Después vinieron los viajes a la ferretería con el encargado, por las piezas del bote, de la toma y del tinaco. En la tienda se vio un manómetro marca Brown, pero no se compró: no tenía adaptador para manguera."),
         ],
         found=[
             ("The stream at the intake had nearly dried up, and the small dam held almost no water.",
              "El arroyo en la toma casi se había secado, y la represita casi no tenía agua."),
         ],
         done=[
             ("Parts bought for the leak, the intake and the tinaco, and the clear silicone.",
              "Se compraron las piezas del bote, de la toma y del tinaco, y el silicón transparente."),
             ("The first map of the system.", "El primer mapa del sistema."),
         ],
         chips=[(("2", "2"), ("trips to the ferretería", "viajes a la ferretería")),
                (("5 gallon bucket", "Cubeta de 5 galones"), ("with a lid: not found yet", "con tapa: todavía no aparece"))],
         map=('system_map.jpg', 'system_map_es.jpg'),
         map_cap=(("The map of the system, as it is now", "El mapa del sistema, como está hoy"),
                  ("First drawn on Dec 2; the same map as on the plan page, with the later finds marked.", "Se hizo el 2 de dic.; es el mismo mapa de la página del plan, con lo que se encontró después.")),
         photos=[
             ('site/pool2025.jpg', ("The same pool in January 2025, full", "El mismo charco en enero de 2025, lleno"),
              ("In early December it held almost no water.", "A principios de diciembre casi no tenía agua."), {}),
             ('journal/dec2_washer_ie.jpg', ("The washer showing IE", "La lavadora marcando IE"),
              ("Dec 2, 2026. IE is its code for a tub that did not fill in time. As of Dec 5 it still comes and goes.", "2 de dic. de 2026. IE es su aviso de que no llenó a tiempo. Al 5 de dic., todavía aparece de vez en cuando."), {}),
             ('parts_lg/sil.jpg', ("The clear silicone, bought", "El silicón transparente, comprado"),
              ("Bought in place of the polyurethane sealant.", "Se compró en vez del sellador de poliuretano."), {}),
             ('parts_lg/gau2.jpg', ("The Brown gauge, seen at the store", "El manómetro Brown, visto en la tienda"),
              ("0 to 150 psi, 1/4 in thread. Not bought yet: no hose adapter.", "De 0 a 150 libras, rosca de 1/4. Todavía no se compró: no tenía adaptador para manguera."), {}),
         ]),
    dict(date='2026-12-01',
         title=("Following the pipe up the hill", "Siguiendo el tubo loma arriba"),
         story=[
             ("The house pipe was followed up the hill, toward where the water comes from.",
              "Se siguió el tubo de la casa loma arriba, hacia donde viene el agua."),
             ("Partway up, a jet was spraying out of the supply pipe onto the slope. Photos and a video of it were taken, then photos of the intake, the small dam and the drilled inlet pipe.",
              "A mitad de camino, un chorro salía del tubo que trae el agua y caía en la loma. Se le tomaron fotos y un video, y después fotos de la toma, de la represita y del tubo con hoyos."),
         ],
         found=[
             ("A leak in the supply pipe: a jet 3 to 6 ft (1 to 2 m) high, from a hole in the small pipe.",
              "Un bote en el tubo que trae el agua: un chorro de 3 a 6 pies (1 a 2 m) de alto, por un hoyo en el tubo chiquito."),
         ],
         done=[
             ("The line walked from the house up to the intake, with photos along the way.",
              "Se caminó la línea de la casa hasta la toma, con fotos por el camino."),
         ],
         chips=[],
         photos=[
             ('site/leak.jpg', ("The leak, Dec 1, 2026", "El bote de agua, 1 de dic. de 2026"),
              ("A jet from a hole on top of the small pipe.", "Un chorro por un hoyo arriba del tubo chiquito."), dict(pos='50% 30%')),
             ('site/intake.jpg', ("The intake", "La toma"),
              ("The drilled inlet pipe, in the pool behind the small dam.", "El tubo con hoyos, en el charco detrás de la represita."), {}),
         ]),
    dict(date='2026-11-29',
         title=("Taking stock, and new filters", "Viendo lo que hay, y filtros nuevos"),
         story=[
             ("The catalog of the water system started: what is there, and how it works today.",
              "Empezó el catálogo del sistema de agua: lo que hay y cómo funciona hoy."),
             ("New filters went into the filter station: three carbon cartridges, with a spin-down filter ahead of them.",
              "Se pusieron filtros nuevos en la estación de filtros: tres cartuchos de carbón, con un prefiltro de malla delante."),
         ],
         found=[
             ("Very weak pressure at the taps: weakest right after new filters, and lower when several people use water at once.",
              "Muy poca presión en las plumas: menos todavía justo después de poner filtros nuevos, y más baja cuando varios usan agua a la vez."),
         ],
         done=[
             ("New filters in the filter station.", "Filtros nuevos en la estación de filtros."),
             ("The household heard why the tinaco matters.", "Se les explicó a los de la casa por qué el tinaco es importante."),
         ],
         chips=[],
         photos=[
             ('site/filters.jpg', ("The filter station", "La estación de filtros"),
              ("The pre-filter at the right, then the three housings.", "El prefiltro a la derecha, y después los tres vasos."), {}),
             ('site/house.jpg', ("The house, where the line ends", "La casa, donde termina la línea"),
              ("Everything in the house and the yard draws from this one pipe.", "Todo en la casa y en el patio coge agua de este mismo tubo."), {}),
         ]),
]

# ------------------------------------------------------------------ labels
H_WHERE = ("Needed, done, still to do", "Lo que hacía falta, lo hecho y lo que falta")
H_NEEDED = ("Needed", "Lo que hacía falta")
H_DONE = ("Done", "Lo hecho")
H_TODO = ("Still to do", "Lo que falta")
PROG_H = ("Phase 1, job by job", "La fase 1, trabajo por trabajo")
H_FOUND = ("Found along the way", "Lo que se fue encontrando")
FOUND_LEDE = ("Things that were not on the list when the work started. Each walk up the hill turned up something new.",
              "Cosas que no estaban en la lista cuando empezó el trabajo. Cada subida a la loma trajo algo nuevo.")
H_DIARY = ("Day by day", "Día a día")
DIARY_LEDE = ("Newest first. Any photo enlarges with a tap.", "Lo más reciente arriba. Cualquier foto se agranda al tocarla.")
H_NEXT = ("What's next", "Lo que viene")
L_FOUND = ("Found", "Se encontró")
L_DONE = ("Done", "Hecho")
L_FROM_LOG = ("From the work guide's log", "Del registro de la guía de trabajo")
PROG_NOTE = ("A started job counts as part done, by its steps. Job 1 counts as done, but its part 2, the broken valve found on Dec 5, is the next job.", "Un trabajo empezado cuenta como hecho en parte, según sus pasos. El Trabajo 1 cuenta como hecho, pero su segunda parte, la llave rota que apareció el 5 de dic., es el próximo trabajo.")
STATUS_WORD = {'fixed': ("fixed", "resuelto"), 'next': ("next", "lo próximo"), 'watch': ("watch it", "echarle un ojo")}
KEY_FOUND, KEY_FIXED, KEY_OPEN = ("found", "apareció"), ("fixed", "resuelto"), ("still open", "sigue abierto")
L_TRACKED = ("tracked with GPS", "grabado con GPS")
L_PHOTOS = ("photos in SW Maps", "fotos en SW Maps")
L_CAMERA = ("more with the camera", "más con la cámara")
L_TIME = ("Where the time went (%s)", "En qué se fue el tiempo (%s)")
L_REST = ("the rest: time around the house, the walk there and back, the looking and the photos", "lo demás: el rato en la casa, la caminata de ida y vuelta, buscar y tomar las fotos")
TABS_NAV = ("Sections", "Secciones")
TABS = [
    ('where', ("Status", "Cómo va")),
    ('found', ("Found", "Hallazgos")),
    ('diary', ("Day by day", "Día a día")),
    ('next', ("Next", "Lo que viene")),
]
