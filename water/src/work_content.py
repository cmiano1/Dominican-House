# Content for work.html, the step-by-step work guide. Every text is a pair: (English, Dominican Spanish).
# Both languages are written in the third person, like the main guide: no "you", no direct commands.
# Built by work_build.py.

MAIN = 'https://cmiano1.github.io/Dominican-House/water/'

TITLE = ("Water work guide, Los Mogotes", "Guía de trabajo del agua, Los Mogotes")
H1 = ("Work guide: phase 1, step by step", "Guía de trabajo: fase 1, paso a paso")
LEDE = ("Five jobs that take the water system from leaking and unstored to sealed, screened and stored. Each job says why it is done, how, how to tell it is right, and what to watch for.",
        "Cinco trabajos que llevan el sistema de agua de botar agua y no guardar nada a quedar sellado, filtrado y con reserva. Cada trabajo dice por qué se hace, cómo, cómo saber que quedó bien y con qué hay que tener ojo.")
BACK = ("Plan, map and buy list", "Plan, mapa y lista de compras")

# code: (English name, Spanish name, what to say in the store)
PARTS = {
 'cpl': ("PVC coupling, 1 in", "Copling de PVC, 1 pulgada", "Copling de PVC de presión, de una pulgada"),
 'pipe': ("PVC pressure pipe, 1 in", "Tubo de PVC de presión, 1 pulgada", "Un tubo PVC de presión de una pulgada"),
 'glue': ("PVC cement", "Pegamento de PVC", "Pegamento de PVC"),
 'saw': ("Hacksaw and sandpaper", "Segueta y lija", "Una segueta y una lija"),
 'cmp': ("Compression coupling", "Unión de compresión", "Unión de compresión de una pulgada, de las que no llevan pegamento"),
 'uni': ("Union, 1 in", "Unión universal, 1 pulgada", "Unión universal de PVC de una pulgada"),
 'bkt': ("5 gallon bucket with lid", "Cubeta de 5 galones con tapa", "Una cubeta de cinco galones con tapa"),
 'mesh': ("Fine plastic mesh", "Malla plástica fina", "Malla plástica fina, de mosquitero"),
 'tie': ("Black zip ties", "Tie wraps negros", "Una funda de tie wraps negros"),
 'cap': ("PVC cap, 3 in", "Tapón de PVC, 3 pulgadas", "Un tapón de PVC de tres pulgadas"),
 'bit': ("Drill bit, 1/4 in", "Broca de 1/4", "Una broca de un cuarto"),
 'bag': ("Cement", "Cemento gris", "Una funda de cemento gris"),
 'bulk': ("Tank fitting", "Adaptador de tanque", "Adaptador de tanque para tinaco"),
 'hole': ("Hole saw", "Sierra copa", "Una sierra copa del tamaño de este adaptador"),
 'flt': ("Float valve", "Boya", "Una válvula de flotador para tinaco"),
 'vlv': ("Ball valve, 1 in", "Llave de bola, 1 pulgada", "Llave de bola de PVC de una pulgada"),
 'tee': ("Tee, 1 in", "Tee, 1 pulgada", "Tee de PVC de una pulgada"),
 'adp': ("Male threaded adapter, 1 in", "Adaptador macho, 1 pulgada", "Adaptador macho de PVC de una pulgada"),
 'elb': ("Elbow, 1 in", "Codo, 1 pulgada", "Codos de PVC de una pulgada, de noventa"),
 'tef': ("Thread tape", "Teflón", "Teflón"),
 'sil': ("Clear silicone", "Silicón transparente", "Un silicón transparente"),
 'gau2': ("Pressure gauge, 1/4 in thread", "Manómetro, rosca de 1/4", "Un manómetro de agua de 150 libras, con rosca de un cuarto"),
 # the broken valve on the slope (Job 1, part 2): the size is what the tape gives, 3/4 in by the photos
 'hvlv': ("Ball valve, glue-on, 3/4 in or 1 in", "Llave de bola de pegar, de 3/4 o de 1 pulgada", "Una llave de bola de PVC de tres cuartos, de las de pegar. Si tiene, con unión universal. (Si la cinta dio 1 pulgada, se pide «de una pulgada».)"),
 'hcpl': ("Pressure couplings, 3/4 in or 1 in", "Coplings de presión, de 3/4 o de 1 pulgada", "Dos coplings de PVC de presión de tres cuartos. (Si la cinta dio 1 pulgada, se pide «de una pulgada».)"),
 'hpipe': ("Pressure pipe, 3/4 in or 1 in", "Tubo de presión, de 3/4 o de 1 pulgada", "Un pedazo de tubo PVC de presión de tres cuartos, si lo venden cortado; si no, un tubo. (Si la cinta dio 1 pulgada, se pide «de una pulgada».)"),
 'cart20': ("Sediment cartridge, 10 in, 20 micron", "Cartucho de sedimento, 10 pulgadas, 20 micras", "Cartucho de sedimento de diez pulgadas, de veinte micras"),
 'cart': ("Sediment cartridge, 10 in, 5 micron", "Cartucho de sedimento, 10 pulgadas, 5 micras", "Cartucho de sedimento de diez pulgadas, de cinco micras"),
}
# parts that share another part's photo (parts/<file>.jpg and parts_lg/<file>.jpg)
PART_IMG = {'cart20': 'cart', 'hvlv': 'vlv', 'hcpl': 'cpl', 'hpipe': 'pipe'}
# A part's photo enlarged: its caption in Spanish is the line to say at the store. In English the caption is the English
# name, and this label leads into the same Spanish line, so the phone can still be shown to the clerk.
SAY_EN = "What to say at the store:"

MISSING = ("still to find", "falta conseguir")
NEXTTRIP = ("next store trip", "próximo viaje")
BACKUP = ("backup", "respaldo")
IFNEEDED = ("only if needed", "solo si hace falta")

# ------------------------------------------------------------------ PROGRESS
# What is done, started and next, the dates, and the day-by-day log live in site_data.py, shared with the plan page.

JOBS = [
# ------------------------------------------------------------------ 1 LEAK
dict(id='leak', n=1, tab=("Leak", "Bote"), short=("the leak", "el bote de agua"),
 title=("Job 1: The leak", "Trabajo 1: El bote de agua"),
 chips=[(("about 2 hours of work", "unas 2 horas de trabajo"), ''), (("then 2 hours to overnight of waiting", "después, de 2 horas a una noche de espera"), ''), (("2 people", "2 personas"), ''), (("water off", "sin agua"), 'bad')],
 why=("A hole on top of the small pipe throws water onto the hill before it reaches the house. Until it is closed, nothing further down can be judged: not the pressure, not the pipe size, not the pump.",
      "Un hoyo arriba del tubo fino bota el agua en la loma antes de que llegue a la casa. Mientras no se tape, no se puede juzgar nada de lo que viene después: ni la presión, ni el grueso del tubo, ni la bomba."),
 photos=[('site/leak.jpg', ("The leak, Dec 1, 2026", "El bote de agua, 1 de dic. de 2026"), ("A jet from a hole on top of the small pipe, about 410 ft below the intake.", "Un chorro que sale de un hoyo arriba del tubo fino, unos 410 pies más abajo de la toma.")),
         ('site/hole.jpg', ("The hole, Dec 4, 2026", "El hoyo, 4 de dic. de 2026"), ("About 1/2 in across, on top of the 1 in pipe. Photographed dry, just before the repair.", "Como de 1/2 pulgada de ancho, arriba del tubo de 1 pulgada. Fotografiado seco, justo antes del arreglo."))],
 gate=[
  ("Everyone at the house knows the water is going off, and the containers are full.", "Todos en la casa saben que se va el agua, y los envases están llenos."),
  ("The new pipe and the couplings are the same size as the old pipe. Checked Dec 4: the pipe at the leak is 1 in.", "El tubo nuevo y los coplings son de la misma medida que el tubo viejo. Revisado el 4 de dic.: el tubo en el bote es de 1 pulgada."),
  ("No rain is expected. PVC cement does not bond to a wet pipe.", "No se espera lluvia. El pegamento de PVC no pega en un tubo mojado."),
 ],
 parts=[('cpl', 'x3', None), ('pipe', ("1 ft piece", "un pedazo de 1 pie"), None), ('glue', 'x1', None), ('saw', 'x1', None), ('cmp', 'x1', BACKUP)],
 tools=("Also: a dry rag, a marker, a tape measure, a sheet of paper.", "Además: un trapo seco, un marcador, una cinta de medir y una hoja de papel."),
 figs=['leak3'],
 steps=[
  dict(t=("Water off at the valve by the intake", "Se corta el agua en la llave junto a la toma"),
   how=("The ball valve with the blue lever, on the pipe just below the intake, is closed: lever across the pipe. At the house, the yard tap is opened and left open so the line can drain.",
        "Se cierra la llave de bola de palanca azul que está en el tubo, un chin más abajo de la toma: palanca atravesada al tubo. En la casa se abre la pluma del patio y se deja abierta para que la línea se vacíe."),
   why=("PVC cement only bonds to dry pipe. Even a trickle ruins the joint.", "El pegamento de PVC solo pega en tubo seco. Hasta un hilito de agua daña la unión."),
   ok=("The jet at the leak drops to a dribble and then stops. With this much pipe, that can take 15 minutes or more.", "El chorro del bote baja a un goteo y después para. Con tanto tubo, eso puede tardar 15 minutos o más.")),
  dict(t=("The pipe is uncovered and cleaned", "Se destapa y se limpia el tubo"),
   how=("About 2 ft (60 cm) on each side of the hole is cleared of soil and leaves and wiped with the rag. The whole stretch is looked over for hairline cracks.",
        "Se despejan unos 2 pies (60 cm) a cada lado del hoyo, quitando tierra y hojas, y se limpia con el trapo. Todo ese tramo se revisa buscando rajaduras finitas."),
   why=("A crack that runs past the cut keeps leaking after the repair. The pipe also has to be free to move a little for the last joint.", "Una rajadura que pase del corte sigue botando agua después del arreglo. Además, el tubo tiene que poder moverse un chin para la última unión."),
   ok=("Clean, sound pipe on both sides. Every crack sits inside the part that will be cut out.", "Tubo limpio y sano a los dos lados. Toda rajadura queda dentro del pedazo que se va a cortar.")),
  dict(t=("Two square cuts", "Dos cortes derechos"),
   how=("Marks go at least 2 in (5 cm) past the damage on each side. A sheet of paper wrapped around the pipe, with its edges lined up, gives a straight line to follow. The hacksaw cuts on the lines.",
        "Se marca por lo menos 2 pulgadas (5 cm) más allá del daño a cada lado. Una hoja de papel enrollada en el tubo, con los bordes parejos, da una línea derecha para seguir. La segueta corta por las líneas."),
   why=("A slanted end does not reach the bottom of the coupling all the way around, and that gap leaks.", "Una punta sesgada no llega al fondo del copling en toda la vuelta, y por ese hueco se bota el agua."),
   ok=("Seen from the side, each cut is straight across.", "Mirado de lado, cada corte se ve derecho.")),
  dict(t=("Ends sanded and dried", "Se lijan y se secan las puntas"),
   how=("Burrs are sanded off inside and outside, and the outer edge is rounded slightly. Both ends are wiped dry, inside too, as far as a finger reaches. If water still trickles from the uphill end, that end is propped up on a rock until it stops.",
        "Las rebabas se lijan por dentro y por fuera, y el borde de afuera se redondea un chin. Las dos puntas se secan con el trapo, también por dentro, hasta donde llega el dedo. Si por la punta de arriba sigue saliendo un hilito, esa punta se levanta sobre una piedra hasta que pare."),
   why=("Burrs scrape the cement off as the pipe slides in. Water in the joint stops it bonding.", "Las rebabas raspan el pegamento cuando el tubo entra. El agua en la unión no deja que pegue."),
   ok=("A finger run inside and outside both ends comes back dry and feels smooth.", "Un dedo pasado por dentro y por fuera de las dos puntas sale seco y no siente filos."),
   warn=("No rag is left inside the pipe. A forgotten plug blocks the whole line.", "No se deja ningún trapo dentro del tubo. Un tapón olvidado tranca toda la línea.")),
  dict(t=("New piece cut, then the dry fit", "Se corta el pedazo nuevo y se prueba en seco"),
   how=("The gap between the two cut ends is measured. The new piece is cut about 1/4 in (6 mm) shorter than the gap. Without glue, a coupling goes on each old end and the new piece goes between them. The pipe is lifted into a gentle bow to let the last end in. A marker line is drawn on the pipe at the edge of each coupling: four marks. Then everything comes apart again.",
        "Se mide el hueco entre las dos puntas cortadas. El pedazo nuevo se corta como 1/4 de pulgada (6 mm) más corto que el hueco. Sin pegamento, se pone un copling en cada punta vieja y el pedazo nuevo entre los dos. El tubo se levanta en un arco suave para que entre la última punta. Con el marcador se hace una raya en el tubo en el borde de cada copling: cuatro marcas. Después todo se desarma otra vez."),
   why=("Each coupling has a small stop in the middle that takes up the difference. The dry fit proves that everything goes together before the glue makes it permanent.", "Cada copling tiene un tope en el medio que ocupa esa diferencia. La prueba en seco demuestra que todo encaja antes de que el pegamento lo deje fijo para siempre."),
   ok=("All four pipe ends reach the stops and the line lies straight, with no strain.", "Las cuatro puntas llegan a los topes y la línea queda derecha, sin forzarse."),
   fig='fit'),
  dict(t=("Glue, one joint at a time", "Se pega, una unión a la vez"),
   how=("The cement is stirred. For each joint: cement all around the pipe end up to the mark, a thinner coat inside the coupling, pushed in to the mark with a quarter turn, held still for 30 seconds, the excess wiped off. The order: a coupling on the uphill end, a coupling on the downhill end, the new piece into the uphill coupling and, last, with the pipe bowed, the free end into the downhill coupling.",
        "El pegamento se revuelve. En cada unión: pegamento en toda la vuelta de la punta del tubo hasta la marca, una capa más fina dentro del copling, se empuja hasta la marca con un cuarto de vuelta, se aguanta quieto 30 segundos y se limpia lo que sobra. El orden: un copling en la punta de arriba, un copling en la punta de abajo, el pedazo nuevo en el copling de arriba y, de último, con el tubo arqueado, la punta libre en el copling de abajo."),
   why=("The cement melts the two surfaces into one. It grabs in seconds, so each joint is finished before the next one is started. A fresh joint pushes itself back out, which is why it is held.", "El pegamento derrite las dos caras y las vuelve una sola. Agarra en segundos, por eso cada unión se termina antes de empezar la otra. Una unión acabada de pegar se empuja sola hacia afuera, y por eso se aguanta."),
   ok=("All four marks sit at the coupling edges. A thin bead of cement shows all the way around each joint.", "Las cuatro marcas quedan en el borde de los coplings. Se ve un cordoncito de pegamento en toda la vuelta de cada unión."),
   warn=("In the heat the cement sets in under a minute. Nothing is twisted or adjusted after the 30 seconds. Cement that has gone thick like jelly is not used.", "Con el calor el pegamento agarra en menos de un minuto. Después de los 30 segundos no se tuerce ni se acomoda nada. El pegamento que está espeso como gelatina no se usa.")),
  dict(t=("The repair rests", "El arreglo descansa"),
   how=("Soil or flat rocks go under the repair so it does not hang. Nobody moves it for at least 2 hours. Overnight is better. Work at the intake fills this time, since the line is already shut.",
        "Se le pone tierra o piedras planas debajo para que no quede colgando. Nadie lo mueve por lo menos en 2 horas. De un día para otro es mejor. Ese tiempo se aprovecha trabajando en la toma, porque la línea ya está cerrada."),
   why=("The joint feels solid in minutes but reaches its strength slowly. Pressure too early pushes it apart.", "La unión se siente firme en minutos, pero coge su fuerza despacio. Si le llega presión antes de tiempo, se abre."),
   ok=("Two hours or more have passed, and the repair has not been stepped on or shifted.", "Han pasado 2 horas o más, y nadie ha pisado ni movido el arreglo.")),
  dict(t=("Water back, and the inspection", "Vuelve el agua y se revisa"),
   how=("The valve by the intake is opened slowly. The yard tap at the house is still open: air sputters out, then the flow steadies, and the tap is closed. With every tap closed the pipe is at its highest pressure, and that is when the repair is inspected.",
        "La llave junto a la toma se abre despacio. La pluma del patio sigue abierta: sale aire a escupidas, después el chorro se empareja y la pluma se cierra. Con todas las plumas cerradas el tubo tiene su presión más alta, y es en ese momento que se revisa el arreglo."),
   why=("A joint that holds with the taps closed holds in every other condition.", "Una unión que aguanta con las plumas cerradas aguanta en cualquier otra situación."),
   ok=("After 10 minutes with all taps closed, a dry finger run around each of the four joints stays dry.", "Después de 10 minutos con todas las plumas cerradas, un dedo seco pasado alrededor de cada una de las cuatro uniones sale seco.")),
 ],
 done=("No water at the repair with all taps closed. The ground below the old leak starts to dry. The taps at the house run stronger than the day before. A photo of the finished repair is taken.",
       "No sale agua en el arreglo con todas las plumas cerradas. La tierra debajo del bote viejo empieza a secarse. Las plumas de la casa tienen más fuerza que el día anterior. Se toma una foto del arreglo terminado."),
 wrong=[
  (("A pipe end will not dry", "Una punta no se deja secar"), ("The compression coupling goes on that end in place of a glued coupling. Its rubber rings seal on a wet pipe. The nuts go hand tight, then a little more.", "En esa punta se pone la unión de compresión en lugar del copling pegado. Sus gomas sellan aunque el tubo esté mojado. Las tuercas se aprietan a mano y un chin más.")),
  (("A glued joint drips", "Una unión pegada gotea"), ("It cannot be glued again. The joint is cut out and redone with the spare coupling and another piece of pipe.", "No se puede volver a pegar. Esa unión se corta y se hace de nuevo con el copling de repuesto y otro pedazo de tubo.")),
  (("More cracks than expected", "Hay más rajaduras de las que se esperaban"), ("The cut-out gets longer. There are 19 ft of new pipe to draw on.", "Se corta un pedazo más largo. Hay 19 pies de tubo nuevo para eso.")),
  (("The couplings are loose or will not go on", "Los coplings quedan flojos o no entran"), ("Wrong size. The job stops, and a ring cut from the old pipe goes to the store.", "Es otra medida. El trabajo se para y se lleva a la ferretería un anillo cortado del tubo viejo.")),
  (("The water comes back weak, or not at all", "El agua vuelve floja o no vuelve"), ("Air is trapped in the line. The lowest tap stays open for a few minutes. At the stream, the intake end has to be fully under water.", "Hay aire atrapado en la línea. La pluma más baja se deja abierta unos minutos. En el arroyo, la punta de la toma tiene que estar completa debajo del agua.")),
 ]),
# ------------------------------------------------------------------ 2 INTAKE
dict(id='intake', n=2, tab=("Intake", "Toma"), short=("the intake", "la toma"),
 title=("Job 2: The intake", "Trabajo 2: La toma"),
 chips=[(("half a day", "medio día"), ''), (("water off for part of it", "sin agua un rato"), 'bad'), (("2 people", "2 personas"), ''), (("mortar needs a night to harden", "la mezcla necesita una noche"), '')],
 why=("Today a pipe with half-inch holes lies in the pool. Leaves plug it, sand gets in, and when the pool drops it draws air. A buried bucket of gravel filters the water and keeps collecting what moves under the stream bed.",
      "Hoy hay un tubo con hoyos de media pulgada acostado en el charco. Las hojas lo tapan, se le mete arena y, cuando el charco baja, chupa aire. Una cubeta enterrada y llena de gravilla filtra el agua y sigue recogiendo la que corre por debajo del arroyo."),
 photos=[('site/intake.jpg', ("The intake, Dec 1, 2026", "La toma, 1 de dic. de 2026"), ("The drilled 3 in pipe lying in a pool that is nearly dry.", "El tubo de 3 pulgadas con hoyos, acostado en un charco casi seco.")),
         ('site/mesh.jpg', ("The inlet pipe, Dec 4, 2026", "El tubo de la toma, 4 de dic. de 2026"), ("Wrapped in mesh, tied with three black zip ties, end capped. The stream was running again after rain.", "Forrado con malla, amarrado con tres tie wraps negros y con la punta tapada. El arroyo volvió a correr después de la lluvia."))],
 gate=[
  ("For the step that opens the line (step 6), the water is off at the valve by the intake and the house knows.", "Para el paso que abre la línea (paso 6), el agua está cortada en la llave junto a la toma y en la casa lo saben."),
  ("A 5 gallon bucket with a lid is in hand. Without it, steps 2, 3 and 5 are done now, the wrapped pipe is buried straight in washed gravel, and the bucket is added later.", "Hay una cubeta de 5 galones con tapa. Si no la hay, ahora se hacen los pasos 2, 3 y 5, el tubo forrado se entierra directo en gravilla lavada y la cubeta se pone después."),
  ("The drill and the 1/4 in bit are at the stream, or the bucket was drilled at the house.", "El taladro y la broca de 1/4 están en el arroyo, o la cubeta se perforó en la casa."),
 ],
 parts=[('bkt', 'x1', MISSING), ('bit', 'x1', None), ('mesh', ("1 yard", "1 yarda"), None), ('tie', ("1 bag", "1 funda"), None), ('cap', 'x1', None), ('bag', ("1 bag", "1 funda"), None)],
 tools=("Also: a drill, a shovel, gloves, the hacksaw blade, a basket or second bucket for washing stones.", "Además: taladro, pala, guantes, la hoja de segueta y una canasta u otra cubeta para lavar las piedras."),
 figs=['intake'],
 steps=[
  dict(t=("The bucket is drilled", "Se perfora la cubeta"),
   how=("About 200 holes of 1/4 in go through the sides and the bottom, two fingers apart. The top hand-width stays solid. One large opening is cut in the side, a hand-width (4 in, 10 cm) above the bottom, for the 3 in pipe: the pipe end is traced with the marker, a ring of holes is drilled on the line, and the disc is cut out with the hacksaw blade.",
        "Se le hacen unos 200 hoyos de 1/4 por los lados y por el fondo, a dos dedos uno del otro. El ancho de una mano en la parte de arriba se deja sin hoyos. En un lado se abre un hueco grande, al ancho de una mano (4 pulgadas, 10 cm) del fondo, para el tubo de 3 pulgadas: se marca la punta del tubo con el marcador, se hace un anillo de hoyos sobre la raya y el disco se corta con la hoja de segueta."),
   why=("Small holes let water in and keep gravel and leaves out. Two hundred of them open more area than the pipe itself, so the bucket still feeds the line with half of them blocked.", "Los hoyos chiquitos dejan pasar el agua y aguantan la gravilla y las hojas. Doscientos hoyos abren más paso que el mismo tubo, así que la cubeta sigue dando agua aunque la mitad se tape."),
   ok=("The 3 in pipe slides through the side opening with little gap. Daylight shows through every small hole.", "El tubo de 3 pulgadas pasa por el hueco del lado casi sin holgura. Se ve la luz por todos los hoyos chiquitos.")),
  dict(t=("Gravel is gathered and washed", "Se busca y se lava la gravilla"),
   how=("Three or four buckets of stream stones, from the size of a fingertip to the size of an egg. Each load is rinsed in a basket or bucket until the water runs clear.",
        "Tres o cuatro cubetas de piedras del arroyo, desde el tamaño de la punta de un dedo hasta el de un huevo. Cada tanda se enjuaga en una canasta o cubeta hasta que el agua salga clara."),
   why=("The gravel is the filter. Unwashed gravel puts its own mud straight into the pipe, and stones smaller than the holes wash through them.", "La gravilla es el filtro. La gravilla sin lavar manda su propio lodo directo al tubo, y las piedras más chiquitas que los hoyos se cuelan por ellos."),
   ok=("A handful dropped in a glass of clean water leaves the water clear.", "Un puñado echado en un vaso de agua limpia deja el agua clara.")),
  dict(t=("The drilled pipe gets its cap and its mesh", "El tubo con hoyos recibe su tapón y su malla"),
   how=("The 3 in cap goes on the open end: glued if the end can be dried, pushed on hard if not. Mesh is wrapped twice around the whole drilled length and over the cap, and tied with a black zip tie every hand-width.",
        "El tapón de 3 pulgadas se pone en la punta abierta: pegado si la punta se deja secar, y si no, metido a presión. La malla se enrolla dos vueltas en todo el largo que tiene hoyos y por encima del tapón, y se amarra con un tie wrap negro cada ancho de mano."),
   why=("With the end closed, water can only enter through the holes, and the mesh stops what the gravel misses.", "Con la punta tapada, el agua solo puede entrar por los hoyos, y la malla aguanta lo que la gravilla deje pasar."),
   ok=("No hole is left uncovered, and the mesh does not slide when pulled.", "No queda ningún hoyo sin cubrir, y la malla no se corre cuando se hala.")),
  dict(t=("The hole is dug", "Se cava el hoyo"),
   how=("In the deepest spot of the pool, wide enough for the bucket plus a hand-width all around, and deep enough that three quarters of the bucket sits below the stream bed. A hand-width of washed gravel goes in the bottom.",
        "En la parte más honda del charco, con espacio para la cubeta y un ancho de mano más alrededor, y tan hondo que tres cuartas partes de la cubeta queden por debajo del fondo del arroyo. En el fondo del hoyo va un ancho de mano de gravilla lavada."),
   why=("Deep means the holes stay under water when the pool drops. The gravel underneath keeps mud off the bottom holes.", "Mientras más honda, más tiempo quedan los hoyos debajo del agua cuando el charco baja. La gravilla de abajo aleja el lodo de los hoyos del fondo."),
   ok=("The bucket stands level, with its rim about a hand-width above the bed.", "La cubeta queda a nivel, con el borde más o menos un ancho de mano por encima del fondo.")),
  dict(t=("The dam is patched", "Se remienda la represita"),
   how=("Loose stones and mud are brushed out of the gaps. Mortar is mixed: 1 part cement to 3 parts clean stream sand, with just enough water for it to hold a ball in the hand. It is pressed hard into every gap from the pool side, and around the pipe where it passes through the dam.",
        "Las piedras sueltas y el lodo se sacan de las grietas. Se liga la mezcla: 1 parte de cemento por 3 de arena limpia del arroyo, con el agua justa para que se pueda hacer una bola en la mano. Se aprieta duro en cada grieta por el lado del charco, y alrededor del tubo donde atraviesa la represita."),
   why=("The dam decides how deep the pool is. A deeper pool keeps the bucket covered through the dry months.", "La represita decide qué tan hondo queda el charco. Un charco más hondo mantiene la cubeta tapada de agua en los meses de seca."),
   ok=("The next day a thumbnail does not dent the mortar. When the pool fills, the water rises to the top of the dam before any gets through.", "Al otro día la uña no marca la mezcla. Cuando el charco se llena, el agua sube hasta arriba de la represita antes de que pase algo."),
   warn=("Wet cement burns skin, so gloves stay on. Water running over fresh mortar washes it out: a row of rocks turns the stream aside until the next day.", "El cemento mojado quema la piel, así que se trabaja con guantes. El agua corriendo sobre la mezcla fresca se la lleva: una hilera de piedras desvía el arroyo hasta el otro día.")),
  dict(t=("Bucket, pipe and gravel go in", "Entran la cubeta, el tubo y la gravilla"),
   how=("The bucket is set in the hole. The wrapped pipe passes through the side opening so that the drilled part lies inside, a hand-width above the bottom. The bucket is filled with washed gravel to the top, and more gravel is packed around the outside. The gap around the pipe is stuffed with a strip of mesh.",
        "La cubeta se asienta en el hoyo. El tubo forrado pasa por el hueco del lado para que la parte con hoyos quede adentro, a un ancho de mano del fondo. La cubeta se llena de gravilla lavada hasta arriba, y se aprieta más gravilla alrededor por fuera. El espacio alrededor del tubo se rellena con una tira de malla."),
   why=("Gravel inside does the filtering. Gravel outside keeps the mud of the stream bed away from the holes.", "La gravilla de adentro es la que filtra. La de afuera aleja de los hoyos el lodo del fondo del arroyo."),
   ok=("No drilled part of the pipe is left uncovered outside the bucket. From the bucket to the dam, the pipe runs downhill the whole way.", "No queda ninguna parte con hoyos destapada fuera de la cubeta. De la cubeta a la represita el tubo va bajando todo el camino."),
   warn=("A hump in the pipe traps air and can stop the flow. Any drilled pipe that sticks out of the bucket is wrapped in mesh and buried in gravel too.", "Un lomo en el tubo atrapa aire y puede parar el agua. Si sobra tubo con hoyos fuera de la cubeta, esa parte también se forra con malla y se entierra en gravilla.")),
  dict(t=("Lid on, rock on top", "Tapa puesta y una piedra encima"),
   how=("The lid is pressed on and a flat rock is set on it.", "La tapa se cierra a presión y se le pone una piedra plana encima."),
   why=("The lid keeps leaves out and is the way in for cleaning. The rock keeps a flood from lifting it.", "La tapa no deja entrar hojas y es por donde se limpia. La piedra evita que una crecida la levante."),
   ok=("The lid comes off by hand, and the top gravel can be stirred.", "La tapa sale con la mano y la gravilla de arriba se puede remover.")),
  dict(t=("The first water is flushed", "Se bota la primera agua"),
   how=("The first minutes run cloudy. At the filter station the bypass is opened and a yard tap runs until the water is clear. Then the bypass is closed and the brass pre-filter is flushed.",
        "Los primeros minutos el agua sale turbia. En los filtros se abre el bypass y se deja correr una pluma del patio hasta que el agua salga clara. Después se cierra el bypass y se purga el prefiltro de bronce."),
   why=("The digging stirred up mud, and fresh mortar gives off lime. Neither belongs in the carbon filters.", "Al cavar se revolvió el lodo, y la mezcla fresca suelta cal. Nada de eso debe llegar a los filtros de carbón."),
   ok=("Clear water in a white cup at the yard tap.", "Agua clara en un vaso blanco en la pluma del patio.")),
 ],
 done=("Clear water reaches the house. The lid lifts and the gravel can be stirred. After the first heavy rain, the brass pre-filter holds far less sand and leaves than it used to.",
       "A la casa llega agua clara. La tapa se levanta y la gravilla se puede remover. Después del primer aguacero, el prefiltro de bronce coge mucha menos arena y hojas que antes."),
 wrong=[
  (("Less water than before", "Llega menos agua que antes"), ("A hump in the pipe is holding air, or too few holes are under water. The slope of the pipe is checked first. More holes can be drilled low on the bucket.", "Un lomo en el tubo está aguantando aire, o hay muy pocos hoyos debajo del agua. Primero se revisa la caída del tubo. Se le pueden hacer más hoyos a la cubeta por la parte de abajo.")),
  (("The bucket lifts or floats", "La cubeta se levanta o flota"), ("More gravel inside and a heavier rock on the lid.", "Más gravilla adentro y una piedra más pesada en la tapa.")),
  (("The dam still leaks", "La represita sigue botando agua"), ("A second layer of mortar goes on once the first is hard and the stream is low.", "Se le da otra capa de mezcla cuando la primera esté dura y el arroyo esté bajito.")),
  (("The water stays cloudy for days", "El agua sigue turbia por días"), ("The gravel was not washed enough. The lid comes off, the top gravel is stirred, and the line is flushed again through the filter bypass.", "La gravilla no se lavó lo suficiente. Se quita la tapa, se remueve la gravilla de arriba y la línea se vuelve a botar por el bypass de los filtros.")),
 ]),
# (Side jobs are in SIDE, after the five jobs: part 2 of Job 1, the broken valve, and the side stub inside Job 2.)
# ------------------------------------------------------------------ 3 TINACO
dict(id='tinaco', n=3, tab=("Tinaco", "Tinaco"), short=("the tinaco", "el tinaco"),
 title=("Job 3: The tinaco", "Trabajo 3: El tinaco"),
 chips=[(("one day", "un día"), ''), (("no outage", "sin corte de agua"), 'ok'), (("2 people", "2 personas"), '')],
 why=("The tinaco is the reserve for dry and muddy days. Its outlet tore out because rigid pipe hung from it, and the outlet sat so low that it drew the mud that settles on the floor. This repair deals with both causes, not only the hole.",
      "El tinaco es la reserva para los días de seca y de agua sucia. La salida se le arrancó porque tenía tubo rígido colgando, y estaba tan abajo que chupaba el lodo que se asienta en el fondo. Este arreglo resuelve las dos causas, no solo el hoyo."),
 photos=[('site/tinaco.jpg', ("The torn outlet, Dec 1, 2026", "La salida arrancada, 1 de dic. de 2026"), ("The fitting tore out of the wall near the base.", "La pieza se arrancó de la pared, cerca de la base."))],
 gate=[
  ("The thumb test passes (step 1). If it fails, the job stops and the project lead decides about a new tank.", "El tinaco pasa la prueba del dedo (paso 1). Si no la pasa, el trabajo se para y quien dirige el proyecto decide si se compra un tinaco nuevo."),
  ("The larger tank fitting, held over the torn hole, covers sound plastic all the way around.", "El adaptador de tanque grande, puesto sobre el hoyo roto, cubre plástico sano en toda la vuelta."),
  ("The threaded neck of the float valve has been held against the hole saw. If the neck is smaller than the saw, the saw is not used for that hole.", "El cuello con rosca de la boya se le arrimó a la sierra copa. Si el cuello es más fino que la sierra, la sierra no se usa para ese hoyo."),
 ],
 parts=[('bulk', ("x3: two of 1 in, one larger with its plug", "x3: dos de 1 pulgada y uno más grande con su tapón"), None), ('hole', 'x1', None), ('flt', 'x1', None), ('vlv', 'x1', None), ('uni', 'x1', None), ('adp', 'x2', None), ('elb', 'x1', None), ('tef', 'x1', None), ('sil', 'x1', IFNEEDED)],
 tools=("Also: a drill, a knife, the marker, a tape measure, bleach and a brush, short pieces of 1 in pipe, a block, a piece of mesh and a zip tie.", "Además: taladro, cuchillo, marcador, cinta de medir, cloro y un cepillo, pedazos cortos de tubo de 1 pulgada, un block, un pedazo de malla y un tie wrap."),
 figs=['tank', 'fitting'],
 steps=[
  dict(t=("The thumb test", "La prueba del dedo"),
   how=("A thumb is pressed hard beside the torn hole, and again on the side that gets the most sun.", "Se aprieta duro con el dedo gordo al lado del hoyo roto, y otra vez en el lado donde más da el sol."),
   why=("Sun makes this plastic brittle. Brittle plastic cracks around any fitting, so repairing it would be wasted work.", "El sol tuesta este plástico. El plástico tostado se raja alrededor de cualquier pieza, así que arreglarlo sería trabajo perdido."),
   ok=("The wall flexes and springs back. If it cracks, flakes or turns to powder, the job stops here.", "La pared cede y vuelve a su sitio. Si se raja, se descascara o se hace polvo, el trabajo se para aquí.")),
  dict(t=("Emptied, laid down and cleaned", "Se vacía, se acuesta y se limpia"),
   how=("The empty tank is laid on its side. The inside is scrubbed, rinsed, washed with one cup of bleach in a few buckets of water, and rinsed again. With the opening toward the light, the walls are checked from inside for cracks.",
        "El tinaco vacío se acuesta de lado. Por dentro se cepilla, se enjuaga, se lava con una taza de cloro en varias cubetas de agua y se vuelve a enjuagar. Con la boca hacia la luz, se revisan las paredes por dentro buscando rajaduras."),
   why=("On its side, the low fittings can be reached through the opening without anyone climbing in. A tank that stood open collects mud and algae.", "Acostado, se llega a las piezas de abajo por la boca sin que nadie se meta. Un tinaco que estuvo abierto junta lodo y lama."),
   ok=("No mud on the floor, no smell, and no line of light through the wall.", "No hay lodo en el fondo, no huele, y no se ve ninguna raya de luz por la pared."),
   warn=("Bleach is mixed with water only, never with another cleaner.", "El cloro se liga solo con agua, nunca con otro producto de limpieza.")),
  dict(t=("The base is made ready", "Se prepara la base"),
   how=("The spot is flat, firm and level, wider than the tank, with nothing sharp underneath. The side that will carry the new outlet faces the filters.", "El lugar es plano, firme y a nivel, más ancho que el tinaco y sin nada filoso debajo. El lado donde va la salida nueva mira hacia los filtros."),
   why=("A full tinaco weighs half a ton or more. On soft or uneven ground it leans, and a stone underneath works a hole through the floor.", "Un tinaco lleno pesa media tonelada o más. En tierra blanda o dispareja se inclina, y una piedra debajo le va abriendo un hoyo en el fondo."),
   ok=("A board laid across the base does not rock.", "Una tabla puesta sobre la base no se mece.")),
  dict(t=("The torn hole becomes the drain", "El hoyo roto pasa a ser el desagüe"),
   how=("The ragged lips around the tear are trimmed with the knife so the surface is flat. The large tank fitting goes through from the inside, with its rubber gasket against the inside wall. The nut goes on outside: hand tight, then a quarter turn. The threaded plug goes into the fitting with teflón.",
        "Los bordes rotos alrededor del hoyo se recortan con el cuchillo para que la superficie quede plana. El adaptador de tanque grande entra desde adentro, con su junta de goma contra la pared de adentro. La tuerca va por fuera: a mano y un cuarto de vuelta más. El tapón de rosca se pone en el adaptador con teflón."),
   why=("The old hole is at the very bottom, which is wrong for an outlet and right for a drain. Opened every few months, it flushes the mud out.", "El hoyo viejo está en el mismo fondo, que es mal sitio para una salida y buen sitio para un desagüe. Abierto cada pocos meses, bota el lodo."),
   ok=("The gasket lies flat on sound plastic all the way around, with at least a finger-width of cover past the tear.", "La goma asienta plana sobre plástico sano en toda la vuelta, cubriendo por lo menos un dedo más allá de la rotura."),
   warn=("If the fitting does not cover the tear, it is not forced. The bolted patch below is the other way.", "Si el adaptador no cubre la rotura, no se fuerza. El parche con tornillos de más abajo es la otra salida.")),
  dict(t=("The new outlet is marked and drilled", "Se marca y se abre la salida nueva"),
   how=("The mark goes 4 in (10 cm) above the inside floor, on a flat part of the wall that faces the filters: not on a rib, not on a curve. The hole saw runs slowly with light pressure. The edge is cleaned with the knife.",
        "La marca va a 4 pulgadas (10 cm) por encima del fondo de adentro, en una parte plana de la pared que mire a los filtros: ni en una costilla ni en una curva. La sierra copa se pasa despacio y sin apretar mucho. El borde se limpia con el cuchillo."),
   why=("Mud settles on the floor. An outlet a hand-width up leaves it there.", "El lodo se asienta en el fondo. Una salida a un ancho de mano del fondo lo deja ahí."),
   ok=("The neck of the 1 in tank fitting passes through snugly and its gasket sits flat.", "El cuello del adaptador de tanque de 1 pulgada pasa justo y su goma asienta plana."),
   warn=("Measured twice, drilled once: a hole in a tank cannot be moved. A fast drill melts the plastic instead of cutting it.", "Se mide dos veces y se taladra una: un hoyo en un tinaco no se puede cambiar de sitio. El taladro rápido derrite el plástico en vez de cortarlo.")),
  dict(t=("Outlet fitting, tank valve and union", "Adaptador de salida, llave del tinaco y unión"),
   how=("The 1 in tank fitting is mounted like the drain: gasket inside, nut outside, hand tight plus a quarter turn. Outside, a male adapter with teflón threads into it, then a short pipe, the tank valve and the union. A block goes under the valve.",
        "El adaptador de tanque de 1 pulgada se monta igual que el desagüe: goma por dentro, tuerca por fuera, a mano y un cuarto de vuelta más. Por fuera se le enrosca un adaptador macho con teflón, y después van un pedazo corto de tubo, la llave del tinaco y la unión universal. Debajo de la llave va un block."),
   why=("The valve shuts the tank off. The union lets the tank be disconnected without cutting. The block carries the weight, because pipe hanging from the fitting is what tore the old one out.", "La llave cierra el tinaco. La unión deja desconectarlo sin cortar. El block carga el peso, porque lo que arrancó la pieza vieja fue el tubo colgando de ella."),
   ok=("The pipe can be let go and nothing sags or pulls on the tank wall.", "Se suelta el tubo y nada se cae ni hala la pared del tinaco.")),
  dict(t=("The float valve at the top", "La boya, arriba"),
   how=("If the tank already has a hole near the top that fits the float valve, it is used. If not, a hole to match the valve's neck is drilled about 4 in (10 cm) below the top of the straight wall, on the side where the hill pipe arrives. The valve is mounted with its gaskets and nut.",
        "Si el tinaco ya tiene arriba un hoyo donde entra la boya, se usa ese. Si no, se abre uno del tamaño del cuello de la boya, unas 4 pulgadas (10 cm) por debajo de donde termina la pared recta, en el lado por donde llega el tubo de la loma. La boya se monta con sus gomas y su tuerca."),
   why=("The float valve closes the inflow when the tank is full, so the hill line does not run to waste.", "La boya cierra la entrada cuando el tinaco se llena, para que el agua de la loma no se bote."),
   ok=("The float arm swings up and down freely and touches neither the wall nor the lid.", "El brazo de la boya sube y baja libre, sin tocar la pared ni la tapa.")),
  dict(t=("The overflow", "El rebose"),
   how=("The second 1 in tank fitting goes in at the same height as the float valve, on the downhill side. A short pipe and an elbow point the water down and away from the base. Mesh is tied over the end.",
        "El segundo adaptador de tanque de 1 pulgada va a la misma altura que la boya, en el lado de la bajada. Un pedazo corto de tubo y un codo mandan el agua hacia abajo y lejos de la base. En la punta se amarra malla."),
   why=("If the float valve ever sticks, the extra water needs a way out that does not wash away the ground under the tank. The mesh keeps mosquitoes and lizards out.", "Si un día la boya se pega, el agua que sobra necesita una salida que no se lleve la tierra de debajo del tinaco. La malla no deja entrar mosquitos ni lagartijas."),
   ok=("The overflow points away from the base, and its end is covered.", "El rebose apunta lejos de la base y tiene la punta cubierta.")),
  dict(t=("The fill test", "La prueba de llenado"),
   how=("The tank is stood on its base with the plug in and the tank valve closed. A hose, or buckets, fill it past the two low fittings. The water level is marked on the outside with the marker, a dry sheet of paper goes under each fitting, and the lid goes on.",
        "El tinaco se para en su base con el tapón puesto y la llave del tinaco cerrada. Con una manguera, o con cubetas, se llena hasta pasar las dos piezas de abajo. El nivel del agua se marca por fuera con el marcador, debajo de cada pieza se pone una hoja de papel seca y se le pone la tapa."),
   why=("The tank is proven on its own before it joins the system. A drip found now takes minutes to fix. A drip found later takes an outage.", "El tinaco se prueba solo antes de entrar al sistema. Un goteo que aparece ahora se arregla en minutos. Uno que aparece después cuesta un corte de agua."),
   ok=("After 15 minutes the paper is dry. The next morning the water is still at the mark.", "A los 15 minutos el papel sigue seco. A la mañana siguiente el agua sigue en la marca."),
   warn=("A weeping fitting gets an eighth of a turn more, never force. If it still weeps, the level is dropped, and the gasket is cleaned and seated again.", "A una pieza que suda se le da un octavo de vuelta más, nunca a la fuerza. Si sigue sudando, se baja el nivel y la goma se limpia y se asienta de nuevo.")),
 ],
 note=(("If no fitting covers the tear: the bolted patch", "Si ningún adaptador tapa la rotura: el parche con tornillos"),
       ("Two pieces of inner-tube rubber and two flat plates, one pair inside and one pair outside, held by four stainless bolts. The clear silicone goes between the layers, on dry, sanded, clean surfaces, and cures for 24 hours before any water. The bolts do the holding. The silicone only fills the gaps, because nothing glues to this plastic. The rubber, the plates and the bolts are not on hand, so this is a stop and a call to the project lead.",
        "Dos pedazos de goma de tubo de neumático y dos placas planas, un par por dentro y un par por fuera, apretados con cuatro tornillos de acero inoxidable. El silicón transparente va entre las capas, sobre superficies secas, lijadas y limpias, y se deja curar 24 horas antes de echarle agua. Los que aguantan son los tornillos. El silicón solo rellena los huecos, porque a este plástico nada se le pega. La goma, las placas y los tornillos no están comprados, así que aquí se para y se llama a quien dirige el proyecto.")),
 done=("The tank stands on a firm base with its lid on, dry at every fitting, and its water level unchanged overnight.",
       "El tinaco está parado en una base firme, con su tapa, seco en todas las piezas y con el agua en el mismo nivel de un día para otro."),
 wrong=[
  (("A fitting drips", "Una pieza gotea"), ("The gasket is dirty or not lying flat. The level is dropped, the fitting comes off, both surfaces are cleaned, and it is mounted again.", "La goma está sucia o no asienta plana. Se baja el nivel, se quita la pieza, se limpian las dos caras y se monta de nuevo.")),
  (("A hole came out too big", "Un hoyo quedó muy grande"), ("The next size of tank fitting, or the bolted patch. It is never packed with silicone.", "Se usa el adaptador de tanque de la medida que sigue, o el parche con tornillos. Nunca se rellena con silicón.")),
  (("A crack starts while tightening", "Sale una rajadura al apretar"), ("The plastic is brittle. The job stops and the project lead decides.", "El plástico está tostado. El trabajo se para y decide quien dirige el proyecto.")),
  (("No bit matches the float valve's neck", "Ninguna broca sirve para el cuello de la boya"), ("The hole is started small and widened with the knife or a round file until the neck just passes.", "El hoyo se empieza chiquito y se va agrandando con el cuchillo o una lima redonda hasta que el cuello pase justo.")),
 ]),
# ------------------------------------------------------------------ 4 VALVES
dict(id='valves', n=4, tab=("Valves", "Llaves"), short=("the valves", "las llaves"),
 title=("Job 4: Valves and the pipe to the filters", "Trabajo 4: Las llaves y el tubo a los filtros"),
 chips=[(("a day of preparation, water on", "un día de preparación, con agua"), 'ok'), (("then half a day, water off", "después medio día, sin agua"), 'bad'), (("2 people", "2 personas"), '')],
 why=("From its height the tinaco gives only about 6 psi, and the hill gives far more. So the tank does not go in the line: it goes beside it. Three valves choose where the house draws from, and the garden hose gives way to 1 in pipe that a pump can use later.",
      "Por su altura el tinaco da solo unas 6 libras, y la loma da mucho más. Por eso el tinaco no va metido en la línea: va al lado. Tres llaves deciden de dónde coge agua la casa, y la manguera de jardín se cambia por tubo de 1 pulgada que después le sirva a la bomba."),
 photos=[],
 gate=[
  ("Job 1, both parts, is finished and dry. In Job 3 the tank held its level overnight.", "El Trabajo 1, las dos partes, está terminado y seco. En el Trabajo 3 el tinaco aguantó su nivel de un día para otro."),
  ("The route from the tinaco to the brass pre-filter has been walked: downhill all the way, clear of feet and machetes.", "Se caminó la ruta del tinaco al prefiltro de bronce: bajando todo el camino, y fuera del paso de la gente y de los machetes."),
  ("The steps have been counted, and there is one 19 ft length of pipe for every 7 steps, plus one.", "Los pasos están contados, y hay un tubo de 19 pies por cada 7 pasos, más uno."),
 ],
 parts=[('vlv', 'x3', None), ('tee', 'x2', None), ('elb', ("as the route needs", "según la ruta"), None), ('adp', ("x3 or more", "x3 o más"), None), ('uni', 'x1', None), ('pipe', ("steps / 7, plus 1", "pasos ÷ 7, más 1"), None), ('cpl', ("1 per pipe", "1 por tubo"), None), ('tef', 'x1', None), ('glue', 'x1', None), ('saw', 'x1', None)],
 tools=("Also: the adapter for the brass pre-filter inlet, the marker, blocks or a shovel for the trench.", "Además: el adaptador para la entrada del prefiltro de bronce, el marcador, y blocks o una pala para la zanja."),
 figs=['schem'],
 rule=("One rule: V2 and V3 are never open at the same time. With both open, hill pressure pushes up into the bottom of the tank and out through the overflow.",
       "Una sola regla: la V2 y la V3 nunca están abiertas a la vez. Con las dos abiertas, la presión de la loma empuja el agua por debajo del tinaco y la bota por el rebose."),
 steps=[
  dict(t=("Dry layout on the ground", "Se presenta todo en el suelo, en seco"),
   how=("Beside the tinaco, at the end of the hill pipe where the garden hose takes over today, the pieces are laid out to match the diagram: tee A, valve V2 and tee B in one straight line. V1 sits on the side opening of tee A, heading up to the float valve. V3 sits on the side opening of tee B, heading to the union at the tank. Each valve is marked V1, V2 or V3 with the marker.",
        "Al lado del tinaco, en la punta del tubo de la loma donde hoy empieza la manguera de jardín, las piezas se ponen en el suelo igual que en el diagrama: la tee A, la llave V2 y la tee B en una línea derecha. La V1 va en la boca del lado de la tee A, subiendo hacia la boya. La V3 va en la boca del lado de la tee B, hacia la unión del tinaco. Cada llave se marca V1, V2 o V3 con el marcador."),
   why=("On the ground a mistake costs nothing. The marks are how everyone at the house will name the valves from now on.", "En el suelo un error no cuesta nada. Con esas marcas es que todos en la casa van a llamar las llaves de ahora en adelante."),
   ok=("The project lead compares the layout with the diagram before any glue is opened.", "Quien dirige el proyecto compara lo presentado con el diagrama antes de abrir el pegamento.")),
  dict(t=("Short pieces are cut, and a second dry fit", "Se cortan los pedazos cortos y se prueba otra vez en seco"),
   how=("Fittings do not glue to each other, only to pipe, so each one is joined to the next by a short piece of about 4 in (10 cm). The longer pieces, up to the float valve and across to the tank union, are measured in place. The whole set of valves is put together without glue.",
        "Las piezas no se pegan una con otra, solo con tubo, así que cada una se une a la siguiente con un pedazo corto de unas 4 pulgadas (10 cm). Los pedazos más largos, el que sube a la boya y el que va a la unión del tinaco, se miden en el sitio. Todo el juego de llaves se arma sin pegamento."),
   why=("Short pieces keep the set small and stiff. Putting it together dry shows whether the handles have room to turn.", "Los pedazos cortos dejan el juego pequeño y firme. Armarlo en seco enseña si las llaves tienen espacio para girar."),
   ok=("Each valve handle turns its full quarter turn without hitting anything.", "El mango de cada llave da su cuarto de vuelta completo sin chocar con nada.")),
  dict(t=("The set of valves is glued, in the shade", "El juego de llaves se pega, a la sombra"),
   how=("Joint by joint, by the glue rule on the first page. Inside each valve the coat of cement is thin. A few minutes after gluing, each handle is turned once.",
        "Unión por unión, siguiendo la regla del pegamento de la primera página. Dentro de cada llave la capa de pegamento va fina. Unos minutos después de pegar, cada mango se gira una vez."),
   why=("Cement that runs into a valve glues its ball in place.", "El pegamento que se corre dentro de una llave le pega la bola."),
   ok=("All three handles still turn. Handle across the pipe means closed. Handle along the pipe means open.", "Los tres mangos siguen girando. Mango atravesado al tubo: llave cerrada. Mango a lo largo del tubo: llave abierta.")),
  dict(t=("The pipe to the filters is laid", "Se tiende el tubo hacia los filtros"),
   how=("From tee B downhill, length by length with a coupling at each joint, ending with the union just before the brass pre-filter. Elbows go only where the route really turns. The pipe rests in a shallow trench, or on blocks every few steps, and is covered.",
        "Desde la tee B hacia abajo, tubo por tubo con un copling en cada unión, terminando con la unión universal justo antes del prefiltro de bronce. Los codos van solo donde la ruta de verdad dobla. El tubo descansa en una zanja llana, o sobre blocks cada pocos pasos, y se tapa."),
   why=("This pipe replaces the garden hose, which chokes the flow. Sun turns bare PVC brittle in a few years, and a pipe on the surface gets stepped on.", "Este tubo sustituye la manguera de jardín, que ahoga el agua. El sol tuesta el PVC destapado en pocos años, y a un tubo por encima de la tierra lo pisan."),
   ok=("The pipe runs downhill the whole way, with no hump. Both of its ends are still open and nothing is connected to the line yet.", "El tubo baja todo el camino, sin lomos. Sus dos puntas siguen abiertas y todavía no hay nada conectado a la línea.")),
  dict(t=("The glue rests while the house gets ready", "El pegamento descansa mientras la casa se prepara"),
   how=("At least 2 hours. In that time the house is told and fills its containers for the second outage.", "Por lo menos 2 horas. En ese tiempo se avisa en la casa y se llenan los envases para el segundo corte de agua."),
   why=("Everything glued so far was done with the water on. Only the next step opens the line.", "Todo lo pegado hasta aquí se hizo con agua en la casa. Solo el paso que sigue abre la línea."),
   ok=("Two hours have passed, and everyone at the house knows the water is about to go off.", "Pasaron 2 horas, y todos en la casa saben que el agua está por irse.")),
  dict(t=("Water off, and the tie-in", "Se corta el agua y se hace el empate"),
   how=("The water is shut off at the blue-lever valve by the intake and a tap is opened at the house, as in Job 1. The garden hose comes off the end of the hill pipe. That end is cut square, sanded, dried and glued into tee A. The pipe from V1 threads into the float valve with teflón. The V3 branch joins the tank at the union. At the bottom, the adapter threads into the brass pre-filter with teflón and the union is closed.",
        "Se cierra la llave de palanca azul junto a la toma y se abre una pluma en la casa, igual que en el Trabajo 1. La manguera de jardín se quita de la punta del tubo de la loma. Esa punta se corta derecha, se lija, se seca y se pega en la tee A. El tubo que sale de la V1 se enrosca en la boya con teflón. El ramal de la V3 se junta con el tinaco en la unión universal. Abajo, el adaptador se enrosca en el prefiltro de bronce con teflón y se cierra la unión."),
   why=("This is the only step of the job that needs the water off, because it opens the line.", "Este es el único paso del trabajo que necesita cortar el agua, porque abre la línea."),
   ok=("Every open end is now connected, and the three valves are closed.", "Todas las puntas abiertas ya están conectadas, y las tres llaves están cerradas."),
   warn=("The hose that comes off is rolled up and kept as a spare. It does not go back in the line.", "La manguera que se quita se enrolla y se guarda de repuesto. No vuelve a la línea.")),
  dict(t=("The last glue rests", "El último pegamento descansa"),
   how=("Two hours at least, overnight if the house can wait, with the three valves closed.", "Dos horas por lo menos, o toda la noche si la casa puede esperar, con las tres llaves cerradas."),
   why=("The joint at tee A takes the full pressure of the hill.", "La unión de la tee A recibe toda la presión de la loma."),
   ok=("Two hours or more on the clock.", "Dos horas o más en el reloj.")),
  dict(t=("Water on, direct mode first", "Vuelve el agua, primero en directo"),
   how=("The blue-lever valve by the intake is opened again. V2 is opened. V1 and V3 stay closed. A tap at the house stays open until the air is out, and is then closed.", "Se vuelve a abrir la llave de palanca azul junto a la toma. Se abre la V2. La V1 y la V3 siguen cerradas. Una pluma de la casa se deja abierta hasta que salga el aire, y después se cierra."),
   why=("Direct mode puts the most pressure on the new joints, so it is the test.", "En directo es que las uniones nuevas reciben más presión, así que esa es la prueba."),
   ok=("After 10 minutes with all taps closed, a dry finger stays dry on every new joint, from tee A down to the pre-filter.", "Después de 10 minutos con todas las plumas cerradas, el dedo seco sale seco en cada unión nueva, desde la tee A hasta el prefiltro.")),
  dict(t=("The tank fills by itself", "El tinaco se llena solo"),
   how=("V1 is opened. Water enters through the float valve, and the tank is watched until it is full.", "Se abre la V1. El agua entra por la boya, y se vigila el tinaco hasta que se llene."),
   why=("From now on the tank refills on its own, day and night, while the house runs on direct pressure.", "De ahora en adelante el tinaco se rellena solo, de día y de noche, mientras la casa usa la presión directa."),
   ok=("The float valve shuts the water off about 2 in (5 cm) below the overflow, and the overflow stays dry.", "La boya corta el agua unas 2 pulgadas (5 cm) por debajo del rebose, y el rebose se queda seco."),
   warn=("If the float valve does not shut, V1 is closed and the float arm is adjusted. If the hill pressure is too much for it, V1 is left half open.", "Si la boya no cierra, se cierra la V1 y se ajusta el brazo de la boya. Si la presión de la loma es mucha para ella, la V1 se deja a medio abrir.")),
  dict(t=("Tank mode is tried", "Se prueba el modo tinaco"),
   how=("V2 is closed. Then V3 and the tank valve are opened. A tap at the house runs on stored water, slowly. Then back to direct: V3 closed first, V2 opened after.", "Se cierra la V2. Después se abren la V3 y la llave del tinaco. Una pluma de la casa corre con agua guardada, despacio. Después se vuelve a directo: primero se cierra la V3 y luego se abre la V2."),
   why=("Closing one before opening the other keeps the rule: V2 and V3 are never open together.", "Cerrar una antes de abrir la otra respeta la regla: la V2 y la V3 nunca están abiertas a la vez."),
   ok=("Water reaches the tap in both modes.", "El agua llega a la pluma en los dos modos.")),
 ],
 done=("Dry joints in both modes. The float valve shuts off by itself. The valves carry their marks. From now on, closing V2 and V3 shuts off the house, with no climb to the stream.",
       "Uniones secas en los dos modos. La boya cierra sola. Las llaves tienen sus marcas. De ahora en adelante, cerrando la V2 y la V3 se le corta el agua a la casa, sin subir al arroyo."),
 wrong=[
  (("A glued joint drips", "Una unión pegada gotea"), ("For a joint below the valves, V2 and V3 are closed. For the joint at tee A, the blue-lever valve by the intake is closed again. The joint is cut out and redone with a coupling and a short piece of pipe.", "Si la unión está de las llaves para abajo, se cierran la V2 y la V3. Si es la unión de la tee A, se vuelve a cerrar la llave de palanca azul junto a la toma. Esa unión se corta y se hace de nuevo con un copling y un pedazo corto de tubo.")),
  (("A threaded joint drips", "Una rosca gotea"), ("It is unscrewed, the old teflón comes off, and 6 to 8 fresh turns go on. It is not tightened harder.", "Se desenrosca, se le quita el teflón viejo y se le dan de 6 a 8 vueltas nuevas. No se aprieta más duro.")),
  (("The overflow runs in direct mode", "El rebose bota agua en directo"), ("V3 was left open. It is closed.", "La V3 se quedó abierta. Se cierra.")),
  (("The float valve will not close", "La boya no cierra"), ("Grit under its seat. V1 is closed, the valve is opened and rinsed, and the arm is adjusted.", "Tiene arenilla en el asiento. Se cierra la V1, la boya se abre y se enjuaga, y se ajusta el brazo.")),
  (("No water in tank mode", "No sale agua en modo tinaco"), ("The tank valve is closed, the level is below the outlet, or air is in the pipe. A tap stays open for a few minutes.", "La llave del tinaco está cerrada, el nivel está por debajo de la salida o hay aire en el tubo. Se deja una pluma abierta unos minutos.")),
 ]),
# ------------------------------------------------------------------ 5 TEST
dict(id='test', n=5, tab=("Test", "Prueba"), short=("the test", "la prueba"),
 title=("Job 5: Test and handover", "Trabajo 5: Prueba y entrega"),
 chips=[(("half a day", "medio día"), ''), (("water on", "con agua"), 'ok'), (("the project lead and everyone at the house", "quien dirige el proyecto y todos en la casa"), '')],
 why=("The building is finished when the pipes are dry. The change is finished when the numbers are written down and everyone at the house can run the system without help.",
      "La construcción termina cuando los tubos están secos. El cambio termina cuando los números están apuntados y todos en la casa saben manejar el sistema sin ayuda."),
 photos=[('site/filters.jpg', ("The filter station", "Los filtros"), ("Brass pre-filter at the right, then housings 1, 2 and 3, with the bypass loop above. Water runs from right to left.", "Prefiltro de bronce a la derecha, después los vasos 1, 2 y 3, con el bypass por arriba. El agua corre de derecha a izquierda."))],
 gate=[
  ("Jobs 1 to 4 have passed their checks.", "Los Trabajos 1 al 4 pasaron sus revisiones."),
  ("A 1 gallon jug is at the kitchen tap and a 5 gallon bucket at the tinaco inlet, with a phone to time them.", "Hay un galón vacío en la pluma de la cocina y una cubeta de 5 galones en la entrada del tinaco, con un celular para tomar el tiempo."),
 ],
 parts=[('cart20', 'x2', NEXTTRIP), ('cart', 'x2', NEXTTRIP), ('gau2', 'x1', NEXTTRIP), ('tee', 'x1', NEXTTRIP), ('tef', 'x1', None)],
 tools=("Also: the marker, tape, the paper wall log, and a card or a piece of board for the wall by the filters.", "Además: el marcador, cinta adhesiva, el registro de papel para la pared, y una tarjeta o un pedazo de tabla para la pared de los filtros."),
 figs=[],
 steps=[
  dict(t=("The sediment cartridges go first", "Los cartuchos de sedimento van primero"),
   how=("This step applies once the 20 micron and 5 micron sediment cartridges are in hand. V2 and V3 are closed and a tap is opened to let the pressure out. Water runs through the station from right to left, so housing 1 is the one next to the brass pre-filter. Its carbon cartridge comes out and the 20 micron sediment cartridge goes in. In housing 2 the carbon comes out and the 5 micron goes in. Housing 3 keeps its carbon block, for taste. Each rubber ring is wiped and wetted, and each housing goes back on hand tight. The carbon cartridges that come out are kept dry as spares.",
        "Este paso se hace cuando ya estén los cartuchos de sedimento de 20 y de 5 micras. Se cierran la V2 y la V3 y se abre una pluma para soltar la presión. El agua pasa por los filtros de derecha a izquierda, así que el vaso 1 es el que está al lado del prefiltro de bronce. Se le saca el cartucho de carbón y se le pone el de sedimento de 20 micras. Al vaso 2 se le saca el de carbón y se le pone el de 5 micras. El vaso 3 se queda con su bloque de carbón, para el sabor. La goma de cada vaso se limpia y se moja, y cada vaso se enrosca a mano. Los cartuchos de carbón que salen se guardan secos, de repuesto."),
   why=("The first cartridge in line takes most of the dirt. The 20 micron catches the coarse silt so the 5 micron behind it lasts longer, and the carbon is left for taste. Sediment cartridges are cheap and made for that. Carbon cartridges are not.", "El primer cartucho de la fila se lleva casi todo el sucio. El de 20 micras aguanta el sucio grueso para que el de 5 micras, que va detrás, dure más, y el carbón queda para el sabor. Los de sedimento son baratos y están hechos para eso. Los de carbón no."),
   ok=("With the water back on, no housing drips. From right to left: pre-filter, 20 micron, 5 micron, carbon.", "Con el agua otra vez puesta, ningún vaso gotea. De derecha a izquierda: prefiltro, 20 micras, 5 micras, carbón."),
   warn=("A 20 micron and a 5 micron cartridge look alike. The number on each label or box is checked before it goes in.", "Un cartucho de 20 micras y uno de 5 se parecen. Se revisa el número en la etiqueta o en la caja antes de ponerlo."),
   fig='filters', link=('station', ("The filter station: setup and swaps", "Los filtros: cómo van y cuándo se cambian"))),
  dict(t=("The flow tests", "Las pruebas del chorro"),
   how=("The kitchen tap is opened all the way and a 1 gallon jug is filled while the seconds are counted: once in Direct mode and once in Tinaco mode. Gallons per minute = 60 ÷ seconds. Then the line supply: the seconds to fill a 5 gallon bucket at the tinaco inlet.",
        "Se abre completa la pluma de la cocina y se llena un galón mientras se cuentan los segundos: una vez en modo Directo y otra en modo Tinaco. Galones por minuto = 60 ÷ segundos. Después, el agua que trae la línea: los segundos para llenar una cubeta de 5 galones en la entrada del tinaco."),
   why=("It is the baseline for today. Every later change, a bigger pipe or the pump, gets compared with it, so it is measured the same way every time.", "Es la medida de base de hoy. Todo cambio que venga después, un tubo más gordo o la bomba, se compara con ella, por eso se mide siempre de la misma forma."),
   ok=("Three numbers are in the wall log. Under 2.5 minutes for the bucket means the line keeps the tank full.", "Hay tres números en el registro de la pared. Menos de 2.5 minutos para la cubeta quiere decir que la línea mantiene el tinaco lleno."),
   link=('record', ("The record: the measurements and the boxes", "El registro: las medidas y los cuadros"))),
  dict(t=("The gauge, when it arrives", "El manómetro, cuando llegue"),
   how=("The gauge and its three pieces are still to be bought. Once they are in hand, V2 and V3 are closed and a tee is glued into the line just before the pre-filter, with the female adapter glued to its side opening. The bushing threads into the adapter and the gauge into the bushing, each with teflón. After 2 hours, two readings are taken: all taps closed, then two taps open. Both go in the wall log.",
        "El manómetro y sus tres piezas todavía hay que comprarlos. Cuando estén, se cierran la V2 y la V3 y se pega una tee en la línea justo antes del prefiltro, con el adaptador hembra pegado en la boca del lado. El bushing se enrosca en el adaptador y el manómetro en el bushing, cada uno con teflón. Después de 2 horas se toman dos lecturas: con todas las plumas cerradas y luego con dos abiertas. Las dos se apuntan en el registro de la pared."),
   why=("Taps closed shows the true height of the stream above the house. Two taps open shows whether the pipe can keep up. Those two numbers decide between bigger pipe and the pump in phase 2.", "Con las plumas cerradas se ve la altura real del arroyo sobre la casa. Con dos abiertas se ve si el tubo da abasto. Esos dos números deciden en la fase 2 entre tubo más gordo y la bomba."),
   ok=("30 psi or more with two taps open means the pipe is fine. Under 15 means the lower pipe is the choke.", "30 libras o más con dos plumas abiertas quiere decir que el tubo está bien. Menos de 15 quiere decir que el tubo de abajo es el que ahoga."),
   warn=("Above 85 psi with the taps closed, the work stops until the plan is checked: the thin pipe and the filter housings have limits. A metal bushing in a plastic adapter goes hand tight plus one turn at most, or the plastic splits.", "Si marca más de 85 libras con las plumas cerradas, el trabajo se para hasta revisar el plan: el tubo fino y los vasos de los filtros tienen su límite. Un bushing de metal en un adaptador plástico se aprieta a mano y una vuelta más como mucho, o el plástico se raja."),
   fig='gauge'),
  dict(t=("Labels, the card and the wall log", "Las marcas, la tarjeta y el registro de la pared"),
   how=("Each valve carries its name. A card with the positions below goes on the wall by the filters, and the paper wall log goes up beside it.", "Cada llave tiene su nombre. En la pared de los filtros se pone una tarjeta con las posiciones de abajo, y al lado se pone el registro de papel."),
   why=("The system has to work when the people who built it are away.", "El sistema tiene que funcionar cuando los que lo armaron no estén."),
   ok=("The card and the log can be read from where a person stands at the filters.", "La tarjeta y el registro se pueden leer desde donde uno se para frente a los filtros."),
   card=True),
  dict(t=("Everyone switches it once", "Cada quien lo cambia una vez"),
   how=("Each person at the house walks to the tinaco and sets the three everyday positions in turn: normal, stream low, stream muddy, then back to normal. Each time a valve is closed before the next one is opened, and each person says out loud which valve does what.",
        "Cada persona de la casa va hasta el tinaco y pone las tres posiciones del día a día, una tras otra: normal, arroyo bajito, arroyo sucio, y de vuelta a normal. Cada vez se cierra una llave antes de abrir la otra, y cada quien dice en voz alta qué hace cada llave."),
   why=("People keep what they have done with their own hands. A system that only one person understands stops working the day that person is away.", "A la gente se le queda lo que hace con sus propias manos. Un sistema que solo entiende una persona deja de funcionar el día que esa persona no está."),
   ok=("Each person sets the three everyday positions without looking at the card.", "Cada persona pone las tres posiciones del día a día sin mirar la tarjeta.")),
  dict(t=("The routines start", "Empiezan las rutinas"),
   how=("The upkeep is small, and it is what keeps the gain. The routines table on the start page says what is done, when, and by whom.", "El mantenimiento es poco, y es lo que conserva lo ganado. La tabla de las rutinas, en la página de inicio, dice qué se hace, cuándo y quién lo hace."),
   link=('routines', ("The routines", "Las rutinas"))),
 ],
 done=("The repair is dry and the tank is full. The taps run stronger in direct mode and the filters last weeks between changes. Everyone at the house can set the three everyday positions. The numbers are in the wall log. Once the gauge is in: 30 psi or more with two taps open.",
       "El arreglo está seco y el tinaco lleno. Las plumas tienen más fuerza en directo y los filtros duran semanas entre un cambio y otro. Todos en la casa saben poner las tres posiciones del día a día. Los números están en el registro de la pared. Cuando esté el manómetro: 30 libras o más con dos plumas abiertas."),
 wrong=[]),
]

# Side jobs shown inside a job's page, keyed by the job they belong to. Each has an id (its anchor on the page),
# a title, chips and "Why."; then, as the work needs, "Where." and "The decision.", photos, a "What was done" box (did,
# left), the "Before starting" checks (gate), parts with a tools line, steps and the "This is done when" box (done).
# go: the label of the button to it in the job's status box; a side job without go gets no button.
SIDE = {
'leak': dict(id='hillvalve',
 go=("Go to the steps for the broken valve", "Ir a los pasos de la llave rota"),
 title=("Part 2, added Dec 5: the broken valve on the slope", "Segunda parte, añadida el 5 de dic.: la llave rota de la ladera"),
 chips=[(("next", "lo próximo"), 'bad'), (("about 1 hour, then the glue rests", "como 1 hora, y después descansa el pegamento"), ''), (("water off", "sin agua"), 'bad')],
 why=("On the open slope, an older inline ball valve on the main line is wrapped in black tape from someone's earlier repair and still sprays from the middle of its body, where the stem sits. The wide muddy patch around it shows it has leaked for a long time. With the taps closed, the water there pushes at about 30 to 45 psi, and tape cannot hold that.",
      "En la ladera abierta, una llave de bola vieja de la línea principal está forrada con cinta negra de un arreglo que alguien le hizo antes, y sigue echando un chorro por el medio del cuerpo, donde entra el eje del mango. El lodazal ancho que tiene alrededor dice que lleva mucho tiempo botando agua. Con las plumas cerradas, el agua ahí empuja con unas 30 a 45 libras, y eso la cinta no lo aguanta."),
 where=("On the main line, on the open slope below the large tree: about 435 ft (133 m) from the porch, about 350 ft (106 m) from the tinaco and about 765 ft (233 m) below the Dec 4 repair, in straight lines. Near it, along the path, the pipe shows above ground in a few spots.",
        "En la línea principal, en la ladera abierta debajo del árbol grande: a unos 435 pies (133 m) de la galería, a unos 350 pies (106 m) del tinaco y unos 765 pies (233 m) más abajo del arreglo del 4 de dic., en línea recta. Cerca de ella, a lo largo del camino, el tubo se ve por encima de la tierra en algunos sitios."),
 decision=("A new glue-on ball valve goes in, not a plain coupling. A working valve here lets the lower part of the line be shut off for repairs without the climb to the stream, and it stays open the rest of the time. One with union ends (\"con unión universal\") is the better buy if the store has one, because it can be swapped later without cutting the pipe. A plain coupling also stops the leak, with one less part to fail: it is the fallback if no valve of the right size is found.",
           "Se pone una llave de bola nueva de las de pegar, no un copling solo. Una llave que sirva aquí deja cortar el agua de la parte de abajo de la línea para un arreglo sin subir al arroyo, y el resto del tiempo se queda abierta. Si en la ferretería hay una con unión universal, esa es la mejor compra, porque después se puede cambiar sin cortar el tubo. Un copling solo también tapa el bote y tiene una pieza menos que se pueda dañar: se pone si no aparece una llave de la medida."),
 photos=[('site/brokenvalve.jpg', ("The broken valve, Dec 5, 2026", "La llave rota, 5 de dic. de 2026"), ("Wrapped in black tape from an earlier repair, and spraying from the middle of its body. The tape measure lies across the pipe beside it.", "Forrada con cinta negra de un arreglo de antes, y echando un chorro por el medio del cuerpo. La cinta de medir está atravesada sobre el tubo de al lado."))],
 gate=[
  ("The bare pipe beside the valve is measured with a tape wrapped around it: about 3.3 in (8.4 cm) is 3/4 in, about 4.1 in (10.5 cm) is 1 in. The photos suggest 3/4 in, against 1 in at the Dec 4 hole. The tape decides, and the parts are bought in that size.",
   "El tubo pelado al lado de la llave se mide con una cinta enrollada alrededor: unas 3.3 pulgadas (8.4 cm) de vuelta es tubo de 3/4, unas 4.1 pulgadas (10.5 cm) es de 1 pulgada. Las fotos apuntan a 3/4, y en el hoyo del 4 de dic. era de 1 pulgada. La cinta decide, y las piezas se compran de esa medida."),
  ("If the tape says 3/4 in, the main line narrows somewhere between the Dec 4 repair and this valve. Where it steps down gets noted on the way down, because that stretch limits the flow to the house.",
   "Si la cinta dice 3/4, la línea principal se achica en algún punto entre el arreglo del 4 de dic. y esta llave. Bajando se apunta dónde cambia, porque ese tramo es el que limita el agua que llega a la casa."),
  ("Everyone at the house knows the water is going off, and the containers are full.", "Todos en la casa saben que se va el agua, y los envases están llenos."),
  ("No rain is expected. PVC cement does not bond to a wet pipe.", "No se espera lluvia. El pegamento de PVC no pega en un tubo mojado."),
 ],
 parts=[('hvlv', 'x1', NEXTTRIP), ('hcpl', 'x2', NEXTTRIP), ('hpipe', ("about 1 ft", "como 1 pie"), NEXTTRIP), ('glue', 'x1', None), ('saw', 'x1', None)],
 tools=("Also: a dry rag, a marker and the tape measure. If the pipe is 1 in, the spare coupling and the leftover 1 in pipe from Dec 4 cover part of this.",
        "Además: un trapo seco, un marcador y la cinta de medir. Si el tubo es de 1 pulgada, el copling de repuesto y el tubo de 1 pulgada que sobró el 4 de dic. cubren parte de esto."),
 steps=[
  dict(t=("Water off at the valve by the intake", "Se corta el agua en la llave junto a la toma"),
   how=("Everyone at the house is told. The ball valve with the blue lever, just below the intake, is closed: lever across the pipe. At the house, the yard tap is opened and left open so the line can drain.",
        "Se les avisa a todos en la casa. Se cierra la llave de bola de palanca azul, un chin más abajo de la toma: palanca atravesada al tubo. En la casa se abre la pluma del patio y se deja abierta para que la línea se vacíe."),
   why=("PVC cement only bonds to dry pipe. Even a trickle ruins the joint.", "El pegamento de PVC solo pega en tubo seco. Hasta un hilito de agua daña la unión."),
   ok=("The spray at the taped valve drops to a dribble and then stops.", "El chorro de la llave con cinta baja a un goteo y después para.")),
  dict(t=("The pipe is uncovered on both sides", "Se destapa el tubo a los dos lados"),
   how=("The mud and grass around the old valve are cleared away, and the pipe is dug free for a foot or more past each end of the valve.",
        "Se quitan el lodo y la yerba alrededor de la llave vieja, y el tubo se saca de la tierra un pie o más pasando cada punta de la llave."),
   why=("The last coupling only slides on if one side of the pipe can move a little.", "El último copling solo entra si un lado del tubo se puede mover un chin."),
   ok=("Clean, sound pipe for a foot or more past each end of the valve, and the pipe can be lifted a little by hand.", "Tubo limpio y sano un pie o más pasando cada punta de la llave, y el tubo se deja levantar un chin con la mano.")),
  dict(t=("The new valve gets its two short pieces", "La llave nueva recibe sus dos pedacitos de tubo"),
   how=("On the ground, in the shade, a short piece of pipe about 4 in (10 cm) long is glued into each end of the new valve, with only a thin coat of cement inside the valve. A few minutes later the handle is turned once.",
        "En el suelo, a la sombra, se pega un pedacito de tubo de unas 4 pulgadas (10 cm) en cada punta de la llave nueva, con una capa fina de pegamento dentro de la llave, nada más. Unos minutos después se gira el mango una vez."),
   why=("Fittings glue only to pipe, not to each other. Cement that runs into a valve glues its ball in place.", "Las piezas no se pegan una con otra, solo con tubo. El pegamento que se corre dentro de una llave le pega la bola."),
   ok=("The handle still turns its full quarter turn.", "El mango todavía da su cuarto de vuelta completo.")),
  dict(t=("The old valve is cut out", "Se corta la llave vieja"),
   how=("The new valve with its two pieces is held alongside the line, and both cuts are marked to its length plus about 1/4 in (6 mm), past the old valve's sockets and the tape. A sheet of paper wrapped around the pipe gives a straight line to follow, and the hacksaw cuts on the marks.",
        "La llave nueva con sus dos pedacitos se pone al lado de la línea, y se marcan los dos cortes a su largo más como 1/4 de pulgada (6 mm), pasando las campanas de la llave vieja y la cinta. Una hoja de papel enrollada en el tubo da una línea derecha para seguir, y la segueta corta por las marcas."),
   why=("The couplings seal only on square cuts in sound pipe. The pipe under the old sockets and the tape cannot be trusted, so it all comes out. The extra 1/4 in is taken up by the stops inside the two couplings.",
        "Los coplings solo sellan en cortes derechos sobre tubo sano. Del tubo que está debajo de las campanas viejas y de la cinta no se puede fiar, así que todo eso sale. El 1/4 de pulgada de más lo ocupan los topes de adentro de los dos coplings."),
   ok=("Both cuts are square, both ends are sound pipe, and the gap matches the new valve with its pieces, plus the 1/4 in (6 mm) for the stops.",
       "Los dos cortes están derechos, las dos puntas son de tubo sano, y el hueco tiene el largo de la llave nueva con sus pedacitos, más el 1/4 de pulgada (6 mm) de los topes.")),
  dict(t=("Ends sanded and dried, then the dry fit", "Se lijan y se secan las puntas, y se prueba en seco"),
   how=("Burrs are sanded off inside and outside, and every end is wiped dry. Without glue, a coupling goes on each old end and the valve with its pieces goes between them; lifting one side of the pipe a little lets the last end in. A marker line is drawn on the pipe at the edge of each coupling: four marks. Then everything comes apart again.",
        "Las rebabas se lijan por dentro y por fuera, y todas las puntas se secan con el trapo. Sin pegamento, se pone un copling en cada punta vieja y la llave con sus pedacitos entre los dos; levantando un chin un lado del tubo entra la última punta. Con el marcador se hace una raya en el tubo en el borde de cada copling: cuatro marcas. Después todo se desarma otra vez."),
   why=("The dry fit proves that everything goes together before the glue makes it permanent. A handle that ends up under the pipe or in the mud cannot be turned later.",
        "La prueba en seco demuestra que todo encaja antes de que el pegamento lo deje fijo para siempre. Un mango que queda debajo del tubo o metido en el lodo después no se puede girar."),
   ok=("All four pipe ends reach the coupling stops, the line lies straight, and the handle points up where a hand can reach it.",
       "Las cuatro puntas llegan a los topes de los coplings, la línea queda derecha y el mango apunta para arriba, donde lo alcanza la mano.")),
  dict(t=("Glue, one joint at a time", "Se pega, una unión a la vez"),
   how=("For each joint: cement all around the pipe end up to the mark, a thinner coat inside the coupling, pushed in to the mark with a quarter turn, held still for 30 seconds, the excess wiped off. Lifting one side of the pipe a little lets the last coupling slide on.",
        "En cada unión: pegamento en toda la vuelta de la punta del tubo hasta la marca, una capa más fina dentro del copling, se empuja hasta la marca con un cuarto de vuelta, se aguanta quieto 30 segundos y se limpia lo que sobra. Levantando un chin un lado del tubo entra el último copling."),
   why=("The cement grabs in seconds, so each joint is finished before the next one is started. A fresh joint pushes itself back out, which is why it is held.",
        "El pegamento agarra en segundos, por eso cada unión se termina antes de empezar la otra. Una unión acabada de pegar se empuja sola hacia afuera, y por eso se aguanta."),
   ok=("A thin bead of cement shows all the way around each joint.", "Se ve un cordoncito de pegamento en toda la vuelta de cada unión."),
   warn=("In the heat the cement sets in under a minute. Nothing is twisted or adjusted after the 30 seconds, and the handle stays pointing up.",
         "Con el calor el pegamento agarra en menos de un minuto. Después de los 30 segundos no se tuerce ni se acomoda nada, y el mango se queda apuntando para arriba.")),
  dict(t=("The repair rests", "El arreglo descansa"),
   how=("Soil or flat rocks go under the new valve so it does not hang. Nobody moves it for at least 2 hours, and overnight is better if the house can wait.",
        "Se le pone tierra o piedras planas debajo a la llave nueva para que no quede colgando. Nadie la mueve por lo menos en 2 horas, y de un día para otro es mejor si la casa puede esperar."),
   why=("The joints feel solid in minutes but reach their strength slowly. This spot takes about 30 to 45 psi with the taps closed, so pressure too early pushes a joint apart.",
        "Las uniones se sienten firmes en minutos, pero cogen su fuerza despacio. Este punto recibe más o menos de 30 a 45 libras con las plumas cerradas, así que si le llega presión antes de tiempo, una unión se abre."),
   ok=("Two hours or more have passed, overnight if the house can wait.", "Han pasado 2 horas o más, o toda la noche si la casa puede esperar.")),
  dict(t=("Water back, and the inspection", "Vuelve el agua y se revisa"),
   how=("The new valve is opened first: handle along the pipe. Then the valve by the intake is opened slowly. The yard tap at the house is still open: air sputters out, then the flow steadies, and the tap is closed. With every tap closed, the new joints are inspected.",
        "Primero se abre la llave nueva: mango a lo largo del tubo. Después se abre despacio la llave junto a la toma. La pluma del patio sigue abierta: sale aire a escupidas, después el chorro se empareja y la pluma se cierra. Con todas las plumas cerradas se revisan las uniones nuevas."),
   why=("With every tap closed the pipe is at its highest pressure. Joints that hold then hold in every other condition.",
        "Con todas las plumas cerradas el tubo tiene su presión más alta. Las uniones que aguantan así aguantan en cualquier otra situación."),
   ok=("After 10 minutes with all taps closed, a dry finger stays dry on every joint and around the valve stem.",
       "Después de 10 minutos con todas las plumas cerradas, un dedo seco sale seco en cada unión y alrededor del eje del mango.")),
 ],
 done=("No water at the valve with all taps closed, the handle turns both ways and is left open, and the muddy patch starts to dry. A photo is taken, and the spot is saved as a point in SW Maps.",
       "No sale agua en la llave con todas las plumas cerradas, el mango gira para los dos lados y la llave se deja abierta, y el lodazal empieza a secarse. Se toma una foto y el sitio se guarda como un punto en SW Maps.")),
'intake': dict(id='stub',
 title=("Done Dec 5: the side stub is closed with a valve", "Hecho el 5 de dic.: el tubito se cerró con una llavecita"),
 chips=[(("done Dec 5", "hecho el 5 de dic."), 'dn')],
 why=("Just below the valve, where the pipe crosses the stream bed, a short side branch let water out all day, before the line even started down the hill, and could pull air into the pipe when the house drew hard. It was found on Dec 4 and held with a branch jammed into it until the next day.",
      "Un chin más abajo de la llave, donde el tubo cruza el arroyo, por un ramalito a un lado se botaba agua todo el día, antes de que la línea empezara a bajar la loma, y cuando la casa halaba mucha agua le podía meter aire al tubo. Apareció el 4 de dic. y se aguantó con una rama metida a presión hasta el otro día."),
 photos=[('site/stub.jpg', ("Before, Dec 4, 2026", "Antes, 4 de dic. de 2026"), ("The open stub. It stepped down through reducers to a thin tube, with mesh over its end.", "El tubito abierto. Se iba achicando con reducciones hasta un tubito, con malla en la punta.")),
         ('site/stubvalve.jpg', ("After, Dec 5, 2026", "Después, 5 de dic. de 2026"), ("The new valve, closed, with the stub strapped to the main pipe with black zip ties.", "La llavecita nueva, cerrada, con el tubito amarrado al tubo principal con tie wraps negros."))],
 did=[("The stub is the branch of a wye on the main pipe. A reducer, a short piece of thin pipe and a small glue-on PVC ball valve with an orange handle went into its socket, in place of the planned cap.",
       "El tubito es el ramal de una Y del tubo principal. En su campana se pegaron una reducción, un pedacito de tubo fino y una llavecita de bola de PVC de mango anaranjado, en lugar del tapón que se había planeado."),
      ("Black zip ties strap the stub to the main pipe, against the push of the water.",
       "Unos tie wraps negros amarran el tubito al tubo principal, para que el empuje del agua no lo afloje."),
      ("The valve opened and closed without trouble and is left closed. It also gives a way to let air out of the top of the line, or drain it, after work.",
       "La llavecita abrió y cerró sin problema y se deja cerrada. También sirve para sacarle el aire a la parte de arriba de la línea, o vaciarla, después de un trabajo.")],
 left=("Left for the next trip up: a dry finger around the new joints and the valve stem. The valve stays closed; it is opened only to let air out after the line has been drained.",
       "Queda para la próxima subida: pasar un dedo seco por las uniones nuevas y alrededor del eje del mango. La llavecita se queda cerrada; solo se abre para sacar el aire después de vaciar la línea.")),
}

# What the walks found, shown on the start page: a heading, then (title, text)
FOUND_H = ("What the Dec 4 and 5 walks found", "Lo que se encontró en las subidas del 4 y el 5 de dic.")
FOUND = [
 (("A shutoff valve by the intake.", "Una llave de paso junto a la toma."), ("A ball valve with a blue lever. It turns the water off for any work on the hill.", "Una llave de bola de palanca azul. Con ella se corta el agua para cualquier trabajo en la loma.")),
 (("An open side stub, now closed.", "Un tubito abierto, ya cerrado."), ("At the stream crossing, letting water out. Found Dec 4, closed with a small ball valve on Dec 5.", "En el cruce del arroyo, botando agua. Apareció el 4 de dic. y se cerró con una llavecita de bola el 5 de dic.")),
 (("The pipe sizes.", "Las medidas del tubo."), ("1 1/2 in thin-wall pipe (printed SDR 41, rated 100 psi) from the stream down to a reducer, which is plenty this close to the top of the line. From there on, about 1 in. The leak was in the 1 in part. At the broken valve on the slope the photos suggest 3/4 in; a tape around the pipe settles it.", "Tubo de pulgada y media de pared fina (marcado SDR 41, de 100 libras) desde el arroyo hasta una reducción, que sobra tan cerca del comienzo de la línea. De ahí para abajo, como de 1 pulgada. El bote de agua estaba en la parte de 1 pulgada. En la llave rota de la ladera las fotos apuntan a 3/4; una cinta alrededor del tubo lo aclara.")),
 (("A small tap that leads nowhere.", "Una llavecita que no va a ningún sitio."), ("On a tee right after the reducer. Opening it only lets water out, so it stays closed. It can drain the upper line.", "En una tee justo después de la reducción. Abrirla solo bota agua, así que se queda cerrada. Sirve para vaciar la parte de arriba de la línea.")),
 (("An older repair.", "Un arreglo viejo."), ("A wrap of black tape on the 1 1/2 in pipe, there since before this trip. Nobody knows its story. It gets a look for drips on every trip up.", "Un forro de cinta negra en el tubo de pulgada y media, que ya estaba desde antes de este viaje. Nadie sabe su historia. Se le echa un ojo por si gotea en cada subida.")),
 (("A broken valve on the slope.", "Una llave rota en la ladera."), ("Found Dec 5 on the main line: an older ball valve wrapped in tape from an earlier repair, still spraying, in a wide muddy patch. Part 2 of Job 1 replaces it.", "Apareció el 5 de dic. en la línea principal: una llave de bola vieja, forrada con cinta de un arreglo de antes, que sigue echando agua en medio de un lodazal ancho. La segunda parte del Trabajo 1 la cambia.")),
 (("Pipe showing on the slope.", "Tubo a la vista en la ladera."), ("Coming over the hill the pipe is mostly buried, but it pokes out in a few spots along the path, where feet, hooves and machetes reach it.", "Bajando la loma el tubo va casi todo enterrado, pero en algunos sitios del camino se asoma, y ahí lo alcanzan los pies, las patas de los animales y los machetes.")),
 (("Water at the intake.", "El agua en la toma."), ("About 7 in (18 cm) deep on Dec 5: a first reading, to compare against in the dry months.", "Como 7 pulgadas (18 cm) de hondo el 5 de dic.: una primera medida, para comparar en los meses de seca.")),
 (("The height.", "La altura."), ("A GPS track walked on Dec 4 puts the intake 115 to 140 ft above the house, in line with the terrain data. That is about 50 to 64 psi with all taps closed.", "Un recorrido con GPS hecho el 4 de dic. pone la toma de 115 a 140 pies más arriba que la casa, parecido a lo que dan los datos del terreno. Eso es de 50 a 64 libras con todas las plumas cerradas.")),
]

# The valve positions, as on the Job 5 card. The one copy: the card in Job 5 (step 4) and En la casa (casa_content.py: its
# page and its printed valve card) are all built from POSITIONS.
# (situation, name of the position, V1 V2 V3): o open, c closed, k left as it is
POSITIONS = [
 (("Normal days", "Días normales"), ("Direct", "Directo"), 'ooc'),
 (("Stream low", "Arroyo bajito"), ("Tinaco", "Tinaco"), 'oco'),
 (("Stream muddy", "Arroyo sucio"), ("Tinaco, not filling", "Tinaco, sin llenar"), 'cco'),
 (("Repairs at the filters or in the house", "Arreglos en los filtros o en la casa"), ("House shut off", "Casa sin agua"), 'kcc'),
]
VSTATE = {'o': ("open", "abierta"), 'c': ("closed", "cerrada"), 'k': ("leave as is", "no se toca")}

def _settings(st):
    """'ooc' -> ("V1 open, V2 open, V3 closed", "V1 abierta, V2 abierta, V3 cerrada"). A valve left as it is goes unnamed."""
    return tuple(', '.join('V%d %s' % (i + 1, VSTATE[c][k]) for i, c in enumerate(st) if c != 'k') for k in (0, 1))

# the work guide's card: (situation, name of the position, the three valves in words)
CARD = [(sit, name, _settings(st)) for sit, name, st in POSITIONS]
CARD_NEVER = ("Never: V2 and V3 open at the same time.", "Nunca: la V2 y la V3 abiertas a la vez.")
# the approved wording for the valve card, used wherever the positions are counted
CARD_WORDS = ("Three positions for everyday life (normal, stream low, stream muddy) and one for repairs.", "Tres posiciones para el día a día (normal, arroyo bajito, arroyo sucio) y una para arreglos.")

# ------------------------------------------------------------------ START PAGE: THE HOUSEHOLD PART
# The work guide is the one home for these. Other pages link to work.html#roles, #call, #routines, #station, #record and #log.
# The start page copy of the rule box also carries the anchor #rule.

# The rule, effective now (approved wording). Shown on the start page and again at the end of Job 5.
RULE = (("Still not drinking water.", "Todavía no es agua de tomar."),
        ("Nothing from the tap goes in a mouth or an ice tray. Until the purifier arrives, drinking, coffee, cooking and ice water come from botellones, or the water is boiled. The purifier comes in phase 3. Nothing in phase 1 makes the water safe to drink: cattle graze above the intake, and carbon filters do not kill germs.",
         "Nada de la pluma va a la boca ni a la bandeja de hielo. Hasta que llegue el purificador, el agua para tomar, el café, cocinar y el hielo sale de botellón, o se hierve. El purificador llega en la fase 3. Nada de la fase 1 deja el agua buena para tomar: arriba de la toma pastan vacas, y los filtros de carbón no matan microbios."))

# Short links near the top of the start page: (anchor, label)
JUMP_LABEL = ("Further down this page", "Más abajo en esta página")
JUMP = [('roles', ("Who does what", "Quién hace qué")), ('call', ("Call Chris when", "Llamar a Chris si...")), ('routines', ("Routines", "Las rutinas")),
        ('station', ("The filter station", "Los filtros")), ('record', ("The record", "El registro")), ('log', ("Day-by-day log", "Lo que se hizo, día por día"))]

ROLES_H = ("Who does what", "Quién hace qué")
ROLES = [
 (("Everyone at the house", "Todos en la casa"), [
  ("Follows the rule: nothing from the tap goes in a mouth or an ice tray.", "Cumplen la regla: nada de la pluma va a la boca ni a la bandeja de hielo."),
  ("Drinks and makes ice only from botellón, and later from the purifier.", "Para tomar y para el hielo usan solo agua de botellón, y más adelante la del purificador."),
  ("Knows the three everyday valve positions.", "Conocen las tres posiciones de las llaves para el día a día."),
  ("Tells the groundskeeper when the taps go weak or the water looks cloudy.", "Le avisan al encargado cuando las plumas pierden fuerza o el agua se ve turbia.")]),
 (("Groundskeeper", "El encargado"), [
  ("Builds phase 1, and says so when a check does not pass.", "Hace el trabajo de la fase 1, y avisa cuando una revisión no pasa."),
  ("Once the purifier is in: fills it every morning and backwashes it when it slows.", "Cuando esté el purificador: lo llena cada mañana y le hace retrolavado cuando se pone lento."),
  ("After heavy rain: stirs the intake's top gravel and flushes the brass pre-filter.", "Después de un aguacero: remueve la gravilla de arriba en la toma y purga el prefiltro de bronce."),
  ("When the taps go weak: checks the filters first, then walks the line.", "Cuando las plumas pierden fuerza: revisa primero los filtros y después camina la línea."),
  ("Swaps the sediment cartridges using the station card.", "Cambia los cartuchos de sedimento con la tarjeta de los filtros."),
  ("Monthly: a photo of the pool, a gauge reading and the kitchen tap flow test, all written in the wall log, then a photo of the log to WhatsApp.", "Cada mes: una foto del charco, una lectura del manómetro y la prueba del chorro en la pluma de la cocina, todo apuntado en el registro de la pared, y después una foto del registro al WhatsApp."),
  ("Every three months: opens the tinaco drain and flushes the mud.", "Cada tres meses: abre el desagüe del tinaco y bota el lodo."),
  ("Buys botellones on muddy days.", "Compra botellones los días que el arroyo está sucio.")]),
 (("Project lead (Chris)", "Quien dirige el proyecto (Chris)"), [
  ("Decides and buys the parts.", "Decide y compra las piezas."),
  ("Checks each job's finish line before the next starts.", "Revisa la meta de cada trabajo antes de que empiece el siguiente."),
  ("Takes photos and measurements on visits.", "Toma fotos y medidas en sus visitas."),
  ("Owns the purifier's parts and the E. coli tests on each visit.", "Se encarga de las piezas del purificador y de las pruebas de E. coli en cada visita."),
  ("Restocks tests and cartridges, reads the log, updates the site.", "Repone las pruebas y los cartuchos, lee el registro y pone al día la página.")]),
]
AWAY = (("When the groundskeeper is away", "Cuando el encargado no está"), [
  ("The valves stay where they are.", "Las llaves se quedan como están."),
  ("Drinking water stays botellón.", "El agua de tomar sigue siendo de botellón."),
  ("No cartridge swaps.", "No se cambian cartuchos."),
  ("Call Chris if the house loses water.", "Si la casa se queda sin agua, se llama a Chris.")])

# The one copy of the call list: work.html#call, and En la casa's page and printed card (casa_content.py) use it.
CALL_H = ("Call Chris when", "Llamar a Chris si...")
CALL = [
 ("The house has no water, or a pipe is leaking.", "La casa se queda sin agua, o un tubo está botando agua."),
 ("The water stays cloudy for more than two days.", "El agua sigue turbia por más de dos días."),
 ("The purifier is still slow after a backwash, once it is installed.", "El purificador sigue lento después del retrolavado, cuando ya esté puesto."),
 ("An E. coli test comes out positive.", "Una prueba de E. coli sale positiva."),
 ("A step on the valve card is unclear, or V2 and V3 end up open at the same time.", "Un paso de la tarjeta de las llaves no está claro, o la V2 y la V3 quedan abiertas a la vez."),
 ("The tinaco overflows or stops filling.", "El tinaco bota agua por el rebose o deja de llenarse."),
]

ROUTINES_H = ("Routines", "Las rutinas")
ROUTINES_LEDE = ("One table for the water system and the drinking water together. It holds all of the groundskeeper's load, so the load can be checked with him before anything is added.",
                 "Una sola tabla para el sistema de agua y el agua de tomar. Aquí está todo lo que le toca al encargado, para repasarlo con él antes de añadir algo más.")
GK, CH = ("Groundskeeper", "Encargado"), ("Chris", "Chris")
# (when, what, who)
ROUTINES = [
 (("Every day, once the purifier is in", "Cada día, cuando esté el purificador"), ("Fill it; backwash when it slows", "Se llena; se le hace retrolavado cuando se pone lento"), GK),
 (("After heavy rain", "Después de un aguacero"), ("Stir the intake gravel; flush the pre-filter", "Se remueve la gravilla de la toma; se purga el prefiltro"), GK),
 (("Taps go weak", "Las plumas pierden fuerza"), ("Check the filters first, then walk the line for leaks", "Primero se revisan los filtros, después se camina la línea buscando botes de agua"), GK),
 (("Flow drops at the filters", "Baja el chorro en los filtros"), ("Swap the sediment cartridges (station card)", "Se cambian los cartuchos de sedimento (tarjeta de los filtros)"), GK),
 (("Every month", "Cada mes"), ("Pool photo, gauge reading, kitchen tap flow test, log photo to WhatsApp", "Foto del charco, lectura del manómetro, prueba del chorro en la pluma de la cocina, foto del registro al WhatsApp"), GK),
 (("Every three months", "Cada tres meses"), ("Open the tinaco drain and flush the mud", "Se abre el desagüe del tinaco y se bota el lodo"), GK),
 (("Each visit", "Cada visita"), ("E. coli test of purifier water; purifier parts; restock; read the log; update the site", "Prueba de E. coli del agua del purificador; piezas del purificador; se repone lo que falta; se lee el registro; se pone al día la página"), CH),
]

# The filter station, decision D1. Prices from Ferretería Ochoa, as on the drinking page.
OCHOA_SED = 'https://ochoa.com.do/producto/carctucho-p-filtro-d-sedimento-10-01171238'
OCHOA_CARB = 'https://ochoa.com.do/producto/cartucho-para-filtro-de-carbon-01171240'
STATION_H = ("The filter station", "Los filtros")
STATION_LEDE = ("Water runs from right to left: the brass pre-filter, then three housings. Each one catches finer dirt than the one before, and the carbon at the end is only for taste. None of them makes the water safe to drink.",
                "El agua corre de derecha a izquierda: el prefiltro de bronce y después tres vasos. Cada uno aguanta un sucio más fino que el anterior, y el carbón del final es solo para el sabor. Ninguno deja el agua buena para tomar.")
STATION_KEY = [
 ('P', ("Brass spin-down pre-filter, about 500 µm. Catches sand and leaves. Flushed after heavy rain.", "Prefiltro de bronce, de unas 500 micras. Aguanta la arena y las hojas. Se purga después de un aguacero.")),
 ('1', ("Housing 1, next to the pre-filter: 20 µm sediment cartridge.", "Vaso 1, al lado del prefiltro: cartucho de sedimento de 20 micras.")),
 ('2', ("Housing 2: 5 µm sediment cartridge.", "Vaso 2: cartucho de sedimento de 5 micras.")),
 ('3', ("Housing 3: carbon block, for taste only.", "Vaso 3: bloque de carbón, solo para el sabor.")),
]
STATION_CAP = ("Water runs from right to left. Each stage catches finer dirt than the one before.", "El agua corre de derecha a izquierda. Cada parte aguanta un sucio más fino que la anterior.")
STATION_WHEN_H = ("When they get changed", "Cuándo se cambian")
STATION_WHEN = [
 ("When the flow drops, the groundskeeper swaps the two sediment cartridges, using the filter station card.", "Cuando baja el chorro, el encargado cambia los dos cartuchos de sedimento, con la tarjeta de los filtros."),
 ("The carbon is changed when the taste or smell comes back.", "El carbón se cambia cuando vuelve el sabor o el olor."),
]
STATION_HOW = ("How a swap is done: Job 5, step 1", "Cómo se hace el cambio: Trabajo 5, paso 1")
STATION_BUY = (('At <a href="%s">Ferretería Ochoa</a>: sediment cartridge, 10 in, RD$78.59 (US$1.27) each; <a href="%s">carbon cartridge</a>, 10 in, RD$140.22 (US$2.27). The listing does not give the micron rating, so it is checked at the counter.' % (OCHOA_SED, OCHOA_CARB)),
               ('En <a href="%s">Ferretería Ochoa</a>: cartucho de sedimento de 10 pulgadas, RD$78.59 (US$1.27) cada uno; <a href="%s">cartucho de carbón</a> de 10 pulgadas, RD$140.22 (US$2.27). La página de la tienda no dice las micras, así que se revisan en el mostrador.' % (OCHOA_SED, OCHOA_CARB)))

# The record, decision D2 (names and methods) and D5 (the wall log is the shared record)
REC_H = ("The record", "El registro")
REC_LEDE = ("Three measurements, taken the same way every time so the numbers can be compared from visit to visit. They are written in the wall log by the filters.",
            "Tres medidas, tomadas siempre de la misma forma para que los números se puedan comparar de una visita a otra. Se apuntan en el registro de la pared, junto a los filtros.")
REC_WHEN = ("When:", "Cuándo:")
# fields: (id, label, kind, gallons filled) -- kind 'sec' shows gallons per minute from the seconds typed
MEASURES = [
 dict(name=("Kitchen tap flow", "Chorro de la pluma de la cocina"),
      how=("Fill a 1 gallon jug from the kitchen tap opened all the way and count the seconds. Gallons per minute = 60 ÷ seconds. Do it in Direct mode and in Tinaco mode.",
           "Se llena un galón en la pluma de la cocina, abierta completa, y se cuentan los segundos. Galones por minuto = 60 ÷ segundos. Se hace en modo Directo y en modo Tinaco."),
      when=("Monthly, and after any change at the filters", "Cada mes, y después de cualquier cambio en los filtros"),
      fields=[('kd', ("Direct mode: seconds to fill 1 gallon", "Modo Directo: segundos para llenar 1 galón"), 'sec', 1),
              ('kt', ("Tinaco mode: seconds to fill 1 gallon", "Modo Tinaco: segundos para llenar 1 galón"), 'sec', 1)]),
 dict(name=("Line supply", "Agua que trae la línea"),
      how=("Seconds to fill a 5 gallon bucket at the tinaco inlet. Under 2.5 minutes means the line keeps the tank full.",
           "Segundos para llenar una cubeta de 5 galones en la entrada del tinaco. Menos de 2.5 minutos quiere decir que la línea mantiene el tinaco lleno."),
      when=("Once after phase 1, and when the stream changes", "Una vez al terminar la fase 1, y cuando cambie el arroyo"),
      fields=[('ls', ("Seconds to fill the 5 gallon bucket", "Segundos para llenar la cubeta de 5 galones"), 'sec', 5)]),
 dict(name=("Pressure", "Presión"),
      how=("Gauge ahead of the filters, with all taps closed and with two taps open.", "Manómetro antes de los filtros, con todas las plumas cerradas y con dos plumas abiertas."),
      when=("Monthly, once the gauge is in", "Cada mes, cuando esté el manómetro"),
      fields=[('p0', ("All taps closed (psi)", "Todas las plumas cerradas (libras)"), 'psi', None),
              ('p2', ("Two taps open (psi)", "Dos plumas abiertas (libras)"), 'psi', None)]),
]
REC_MORE = [('date', ("Date of these readings", "Fecha de estas medidas"), 'date'), ('nt', ("Notes", "Notas"), 'text')]
REC_NOTE = ("These boxes save on this phone only. The numbers also go in the wall log by the filters, and once a month a photo of the log goes to the family WhatsApp group.",
            "Estos cuadros se guardan solo en este celular. Los números también se apuntan en el registro de la pared, junto a los filtros, y una vez al mes se manda una foto del registro al grupo de WhatsApp de la familia.")

# The day-by-day log: its entries are in site_data.py (LOG), newest first. Only facts the owner has stated.
LOG_H = ("Day-by-day log", "Lo que se hizo, día por día")
LOG_LEDE = ("Newest first.", "Lo más reciente arriba.")

OFFLINE = ("After one visit with signal, this guide and its photos work offline, so it is opened once at the house before the walk up the hill.",
           "Después de abrirla una vez con señal, esta guía y sus fotos funcionan sin internet, así que se abre una vez en la casa antes de subir la loma.")
