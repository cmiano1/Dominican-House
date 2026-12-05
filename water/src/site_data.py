# One home for what changes as the work goes on: the latest status, the state of the five jobs, the
# chips of the five stations on the plan page, the day-by-day log, and the numbers the pages share.
# Change something here, then run the full build:   python3 water/src/build_all.py
# The plan page and the work guide pick it up in both languages; FACTS reach all four pages.
#
# Every text is a pair: (English, Dominican Spanish), third person in both, never an em dash.
# Dates are written 'YYYY-MM-DD'; the pages show them as "Dec 4" / "4 de dic.".

# ------------------------------------------------------------------ STATUS
# The latest summary line: the plan page hero shows it as "Latest, Dec 4: ..." / "Lo último, 4 de dic.: ...",
# and its date heads "Where the work stands" on the work guide.
# 'next' is the next thing to do: a row in "Where the work stands", with an optional button to its steps.
STATUS = dict(
    date='2026-12-04',
    latest=("leak repaired, intake pipe meshed and capped.",
            "se arregló el bote de agua, y el tubo de la toma ya tiene malla y tapón."),
    next=dict(
        when=("next trip up", "próxima subida"),
        what=("Cap the open side stub found by the intake. Then a photo and a dry-finger check at the leak repair.",
              "Taparle la punta al tubito abierto que apareció junto a la toma. Después, una foto y la revisión con el dedo seco en el arreglo del bote."),
        link=('stub', ("Next: the steps for the side stub", "Lo próximo: los pasos del tubito"))),
)

# ------------------------------------------------------------------ JOBS
# The five jobs of the work guide, by id. Each one:
#   state  'done', 'started', 'next' or 'to do'
#   date   when it was done or started ('next' may carry a planned date; 'to do' needs none)
#   note   one or two sentences for "Where the work stands". Jobs without a note that share a state
#          are listed together on one line ("Jobs 3, 4 and 5: ...").
#   did    what was done, as a list (the box at the top of the job's page); left: what is still left
#   steps  step numbers shown ticked on every phone (a job marked 'done' ticks all its steps)
# The chips follow from state and date: "done Dec 4", "started Dec 4", "next", "not started".
JOBS = {
    'leak': dict(
        state='done', date='2026-12-04',
        note=("The damaged piece was cut out and a new one glued in with couplings. Water reaches the house.",
              "Se cortó el pedazo dañado y se pegó uno nuevo con coplings. A la casa le llega agua."),
        did=[("The water was shut off at the blue-lever valve by the intake. Lifting the intake out of the pool was not needed.",
              "El agua se cortó en la llave de palanca azul que está junto a la toma. No hizo falta sacar la toma del charco."),
             ("The hole was about 1/2 in (12 mm) across, on top of 1 in pipe.",
              "El hoyo tenía como 1/2 pulgada (12 mm) de ancho, arriba de un tubo de 1 pulgada."),
             ("The damaged section was cut out and a new piece of 1 in pipe was glued in with two couplings.",
              "Se cortó el pedazo dañado y se pegó un pedazo nuevo de tubo de 1 pulgada con dos coplings."),
             ("The water went back on the same afternoon, within the hour, sooner than the 2 hours of step 7. The joints held and the house has water.",
              "El agua volvió esa misma tarde, en menos de una hora, antes de las 2 horas del paso 7. Las uniones aguantaron y la casa tiene agua.")],
        left=("Left for the next trip up: a photo of the finished repair, and a dry finger around the four joints with all taps closed.",
              "Queda para la próxima subida: una foto del arreglo terminado, y pasar un dedo seco por las cuatro uniones con todas las plumas cerradas.")),
    'intake': dict(
        state='started', date='2026-12-04',
        note=("The inlet pipe has its mesh and its cap. The bucket, the gravel and the dam patch are still to do.",
              "El tubo de la toma ya tiene su malla y su tapón. Faltan la cubeta, la gravilla y el remiendo de la represita."),
        did=[("The drilled inlet pipe has its cap and its mesh, held with three black zip ties (step 3).",
              "El tubo con hoyos de la toma ya tiene su tapón y su malla, amarrada con tres tie wraps negros (paso 3)."),
             ("After rain, the pool held water again and the stream was running.",
              "Después de la lluvia, el charco volvió a tener agua y el arroyo estaba corriendo."),
             ("Found: an open side stub just below the valve that lets water out. A branch is jammed in it for now.",
              "Se encontró un tubito abierto a un lado, un chin más abajo de la llave, por donde se bota el agua. Por ahora tiene una rama metida a presión.")],
        left=("Left: cap the side stub (next trip up, steps further down this page), find the bucket, wash the gravel, dig the bucket in and patch the dam.",
              "Queda: taparle la punta al tubito (próxima subida, los pasos están más abajo en esta página), conseguir la cubeta, lavar la gravilla, enterrar la cubeta y remendar la represita."),
        steps=[3]),
    'tinaco': dict(state='to do'),
    'valves': dict(state='to do'),
    'test': dict(state='to do'),
}

# ------------------------------------------------------------------ STATIONS
# The chip beside each of the five stations on the plan page: in the hero list and again in "The system today".
# Chip colours: 'ok' white, 'p1' teal (done), 'bad' orange (needs work), 'off' dark (out of service).
STATIONS = {
    1: ('ok', ("mesh on Dec 4", "con malla desde el 4 de dic.")),         # intake
    2: ('bad', ("one open stub", "un tubito abierto")),                   # upper line
    3: ('p1', ("repaired Dec 4", "arreglado el 4 de dic.")),             # leak
    4: ('off', ("offline", "fuera de servicio")),                         # tinaco
    5: ('ok', ("working", "funciona")),                                   # filters and house
}

# ------------------------------------------------------------------ LOG
# The day-by-day log on the work guide (work.html#log), newest first. Only facts the owner has stated.
# A day is 'YYYY-MM-DD'; several days that go together are a tuple of them.
LOG = [
    ('2026-12-04', [
        ("The leak was repaired by cutting out the damaged piece and gluing in a new one with couplings. It no longer leaks.",
         "Se arregló el bote: se cortó el pedazo dañado y se pegó uno nuevo con coplings. Ya no bota agua."),
        ("The valve near the intake was closed for about an hour, then reopened, and water reaches the house.",
         "La llave junto a la toma se cerró como una hora y se volvió a abrir, y el agua llega a la casa."),
        ("The intake pipe was wrapped in mesh and capped.",
         "El tubo de la toma se forró con malla y se le puso tapón."),
        ("An open side stub at the stream crossing was found and plugged with a branch for now; it gets a glued cap next.",
         "En el cruce del arroyo apareció un tubito abierto a un lado; por ahora tiene una rama metida, y lo próximo es pegarle un tapón."),
        ("The walk up the hill was tracked with GPS.",
         "La subida por la loma se grabó con GPS.")]),
    (('2026-12-02', '2026-12-03'), [
        ("Trips to the ferretería with the groundskeeper for the leak, intake and tinaco parts. The clear silicone was bought, and a Brown pressure gauge was seen at the store.",
         "Viajes a la ferretería con el encargado, por las piezas del bote, de la toma y del tinaco. Se compró el silicón transparente y se vio un manómetro marca Brown en la tienda.")]),
    ('2026-12-01', [
        ("Following the pipe toward the source, a leak was found in the supply line.",
         "Siguiendo el tubo loma arriba, se encontró un bote en la línea que trae el agua.")]),
]

# ------------------------------------------------------------------ FACTS
# Numbers the pages share. The prose keeps them as plain text; facts.py (run first by build_all.py) compares
# each value with facts.lock.json, the values the sources hold now, and rewrites every recorded form of a
# changed fact in the English and Spanish sources of all four pages, then updates the lock.
#   value   the number(s) as texts, written exactly as on the page, with any thousands comma or decimals
#   en, es  every literal form the number takes in the sources: {0} is the first value, {1} the second
#   probes  looser patterns: every match must sit inside a recorded form, so no stray copy is missed
# facts.py leaves this block alone. Run "python3 water/src/facts.py --where" to see each occurrence.
FACTS = {
    'pressure': dict(
        about="Pressure at the house with the taps closed, worked out from the height (psi)",
        value=('50', '64'),
        en=['{0} to {1} psi', 'about {0} to {1}.'],
        es=['{0} a {1} psi', '{0} a {1} libras', 'por {0} a {1}.'],
        probes=['{0} to {1}', '{0} a {1}']),
    'height': dict(
        about="Height of the intake above the house (ft)",
        value=('115', '150'),
        en=['{0} to {1} ft'],
        es=['{0} a {1} pies'],
        probes=['{0} to {1}', '{0} a {1}']),
    'tinaco_psi': dict(
        about="Pressure from the tinaco, about 15 ft above the filters (psi)",
        value=('6',),
        en=['about {0} psi', 'roughly {0} psi', 'at {0} psi'],
        es=['unas {0} libras', 'más o menos {0} libras', 'unos {0} psi', 'a {0} psi'],
        probes=['{0} psi', '{0} libras']),
    'pipe_length': dict(
        about="Length of pipe from the intake to the house (ft)",
        value=('1,600',),
        en=['{0} ft'],
        es=['{0} pies'],
        probes=['{0}']),
    'elevations': dict(
        about="Elevation of the intake, then of the house (ft above sea level)",
        value=('1,190', '1,035'),
        en=['{0} ft', '{1} ft'],
        es=['{0} pies', '{1} pies'],
        probes=['{0}', '{1}']),
    'sediment_price': dict(
        about="Sediment cartridge, 10 in, at Ferretería Ochoa (RD$, then US$)",
        value=('78.59', '1.27'),
        en=['RD${0} (US${1})'],
        es=['RD${0} (US${1})'],
        probes=['RD${0}', 'US${1}']),
    'carbon_price': dict(
        about="Carbon cartridge, 10 in, at Ferretería Ochoa (RD$, then US$)",
        value=('140.22', '2.27'),
        en=['RD${0} (US${1})'],
        es=['RD${0} (US${1})'],
        probes=['RD${0}', 'US${1}']),
    'rate': dict(
        about="Exchange rate used for every price (RD$ per US$1)",
        value=('61.80',),
        en=['RD${0} per US$1'],
        es=['RD${0} por US$1'],
        probes=['{0}']),
}
