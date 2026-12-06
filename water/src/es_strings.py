# Dominican Spanish for the water guide. Order matches src/en.json (output of dump.py).
P = lambda n, t, c=None: '<span class="pin">%s</span><span>%s</span>' % (n, t) + (c or '')
# An empty placeholder the build fills from site_data.py (status, station chips, job states). The Spanish keeps it
# exactly as the English has it; the page shows its contents in the reader's language.
DX = lambda k: '<span class="dx" data-d="%s"></span>' % k
ES = [
"Agua para la casa en Los Mogotes",
"Un plan para llevar agua limpia, constante y con presión desde el arroyo hasta las plumas. Aquí se ve lo que hay ahora, por qué no da abasto y qué cambia en tres fases.",
"Ahora: fase 1 de 3, resolver por ahora",
"a unos 1,190 pies de altura",
"a unos 1,035 pies de altura",
"unos 1,600 pies de tubo",
P(1, "Toma en el arroyo", '<span class="chip bad">se tapa</span>'),
P(2, "Línea de arriba, de 3 pulgadas y bajando", '<span class="chip ok">funciona</span>'),
P(3, "Bote de agua en el tubo fino", '<span class="chip bad">arreglar primero</span>'),
P(4, "Tinaco", '<span class="chip off">fuera de servicio</span>'),
P(5, "Filtros y casa", '<span class="chip ok">funciona</span>'),
"Por qué cambiarlo",
"La casa necesita dos cosas de esta línea. Hoy no le llega ninguna de las dos de forma segura.",
"<b>Presión</b>Viene de la altura o de una bomba. El arroyo está unos 150 pies más arriba que la casa, así que altura hay. Un bote de agua y un tubo largo y fino la desperdician.",
"<b>Constancia</b>Viene del agua guardada. Con el tinaco fuera de servicio, la casa vive de lo que dé el arroyo en ese mismo minuto.",
"Toda queja del agua sale de una de esas dos cosas, o de lo que el arroyo arrastra.",
"El agua sale floja, y peor con dos plumas abiertas",
"Causa",
"Un hoyo cerca del comienzo de la línea bota el agua al suelo, y los últimos 1,000 pies van en un tubo de más o menos 1 pulgada.",
"Arreglo",
'Reparación del bote de agua <span class="chip p1">fase 1</span><br>Lectura de presión, y después tubo más gordo o la bomba <span class="chip p2">fase 2</span>',
"Los filtros se tapan rápido y se terminan saltando",
"Por la toma entran hojas y arena fina, y el primer cartucho de la fila es de carbón, así que se lleva todo el sucio.",
'Filtro de gravilla en la toma y cartucho de sedimento de primero <span class="chip p1">fase 1</span>',
"Falta agua en el tiempo de seca",
"El arroyo es chiquito y baja de diciembre a abril. No hay agua guardada para cuando viene poca.",
'Tinaco otra vez en servicio <span class="chip p1">fase 1</span>',
"El agua no es segura para beber",
"Arriba de la toma pastan vacas. Los filtros de carbón mejoran el sabor. No matan bacterias ni parásitos.",
'Cloro en el tinaco o una lámpara UV <span class="chip p3">fase 3</span><br>Mientras tanto, en la casa se bebe agua de botellón o hervida.',
"El sistema hoy",
"Cinco partes en fila, cada una le da agua a la siguiente. Cualquier foto se agranda al tocarla.",
"Los puntos salen del GPS de las fotos del celular, que se desvió debajo de los árboles. La línea azul une los sitios de las fotos; la ruta real del tubo no es exactamente esa.",
'<span class="pin">1</span>Toma <span class="chip bad">se tapa</span>',
"Un tubo de 3 pulgadas con hoyos de media pulgada, acostado en un charco que está casi seco. Las hojas tapan los hoyos y se le mete arena.",
"No se sabe: cuánta agua da el arroyo en febrero y marzo.",
"El mismo charco, enero de 2025",
"La represita de piedra y cemento aguantaba un charco lleno en ese tiempo. Sigue en pie y se puede remendar para que vuelva a llenarse.",
'<span class="pin">2</span>Línea de arriba <span class="chip ok">funciona</span>',
"Tubo de 3 pulgadas que baja a 2 y después a pulgada y media. Tees, un registro con tapón y una llave de paso cerrada.",
"No se sabe: a dónde va el segundo tubo que corre al lado.",
'<span class="pin">3</span>Bote de agua <span class="chip bad">arreglar primero</span>',
"Un hoyo en la parte de arriba del tubo fino, unos 410 pies más abajo de la toma, que tira un chorro de 3 a 6 pies de alto.",
"No se sabe: si ese tubo es de 3/4 o de 1 pulgada. Se mide antes de comprar.",
'<span class="pin">4</span>Tinaco <span class="chip off">fuera de servicio</span>',
"Vacío. La salida se arrancó y dejó un hoyo rajado. Toda su tubería la quitaron.",
"No se sabe: si el plástico todavía sirve. La prueba del dedo lo dice.",
'<span class="pin">5</span>Filtros y casa <span class="chip ok">funciona</span>',
"Un prefiltro de bronce y después tres vasos de filtro con cartuchos de carbón, en la pared de afuera. Todo lo de la casa y el patio sale de esta misma línea.",
"La casa",
"Donde termina la línea. Tres baños, la cocina, una ducha de afuera, la manguera del patio y los aspersores: todo sale de este único tubo.",
'Bomba Truper <span class="chip off">quitada</span>',
"Una bomba de 1/2 HP con tanque de presión de 24 litros, instalada en agosto de 2024 y quitada después. Le llegaba el agua por una manguera de jardín, y lo más seguro es que eso la dejaba sin agua. Vuelve en la fase 2.",
"Altura a lo largo de la línea. La toma está más o menos de 110 a 150 pies más arriba que la casa, lo que da de 45 a 65 libras de presión (psi) con las plumas cerradas. Los datos del terreno son gruesos, así que lo que manda es lo que marque el manómetro en la casa.",
"El arroyo del que depende todo",
"Lo marcado es el terreno que escurre hacia la toma, calculado con datos del terreno. Los puntos azules son por donde el terreno dice que corre el agua.",
"<b>Es un arroyo chiquito, de cabecera.</b> Unas 700 tareas (110 acres) escurren hacia la toma, en una ladera empinada que sube hasta el firme de la loma, a unos 2,850 pies de altura, a menos de kilómetro y medio hacia el oeste.",
"<b>Lo alimenta la lluvia que se cuela por esa ladera</b> y brota en filtraciones y manantiales chiquitos. Los datos no pueden confirmar un solo manantial de montaña. Caminando arroyo arriba se sabría.",
"<b>Una cuenca tan chiquita sube y baja con la temporada.</b> En Villa Altagracia caen unos 2,150 mm de lluvia al año, y el 72% cae de mayo a noviembre. De diciembre a abril llueve como la mitad cada mes, así que el agua bajita de ahora es lo normal. Febrero y marzo suelen ser los más secos.",
"<b>Arroyo arriba casi todo es monte,</b> que guarda el agua y la mantiene más limpia. El potrero abierto queda justo alrededor de la toma y un chin más arriba.",
"<b>¿Es buena fuente?</b> Para lavar, bañarse y el patio, sí, y queda más arriba que las casas. Para beber, no. Las vacas en el arroyo dejan bacterias y parásitos que los filtros de carbón no quitan. Sacar los animales de los últimos cientos de pies antes de la toma es la mejora más barata.",
"<b>Lo que no apareció:</b> registros del caudal de este arroyo. No sale en los mapas públicos. Las fotos de la familia de enero y marzo de 2025 muestran el charco lleno. Una foto del charco cada mes va armando el registro que nadie más tiene.",
"El plan",
"Tres fases. Cada una se apoya en la anterior, y cada una termina con una medida que decide la siguiente.",
"Fase 1: Resolver por ahora <small>esta semana</small>",
"Trabajo",
"Se tapa el bote de agua. Se arma la toma con gravilla y se remienda la represita. Se repara el tinaco y se conecta con un bypass. Se pone un cartucho de sedimento de primero en los filtros.",
"Para la casa",
"Más presión en las plumas. Un tinaco lleno en reserva para los días de seca o de agua sucia. Dos posiciones de las llaves que hay que aprenderse.",
"Funcionó si",
"El manómetro en una llave de manguera marca 30 libras o más con dos plumas abiertas, y los filtros duran semanas entre un cambio y otro.",
"Fase 2: Presión <small>la próxima etapa</small>",
"La bomba Truper vuelve después del tinaco, alimentada con tubo de 1 pulgada. Los aspersores y la manguera del patio pasan a tener su propio ramal antes de la bomba.",
"Buena presión aunque se esté usando el agua del tinaco. La bomba necesita luz y un breaker. El agua del patio deja de gastar los filtros.",
"Se pueden usar dos duchas a la vez con el agua del tinaco.",
"Fase 3: Agua para beber <small>más adelante</small>",
"Se pone cloro dosificado en el tinaco o una lámpara UV después de los filtros. Las vacas se mantienen fuera de los últimos cientos de pies antes de la toma.",
"Agua de la pluma que se puede beber.",
"Un análisis de laboratorio del agua de la pluma sale limpio.",
"Después de la fase 1",
"La misma loma con tres cambios: un filtro de gravilla en el charco, sin bote de agua y un tinaco lleno conectado al lado de la línea.",
"Los números que deciden lo que sigue",
"Medida",
"Lo que indica",
"Manómetro en una llave de manguera, con todas las plumas cerradas",
"La altura real del arroyo sobre la casa. Cada 10 libras son unos 23 pies.",
"El mismo manómetro, con dos plumas abiertas",
"Regla sencilla: por encima de 30 libras, el tubo está bien. Por debajo de 15, el tubo de abajo es el que ahoga la línea: toca ponerlo más gordo o apoyarse en la bomba.",
"Segundos para llenar una cubeta de 5 galones en el tinaco",
"Menos de 2 minutos y medio quiere decir que la línea mantiene el tinaco lleno y le sobra.",
"El dedo gordo apretado duro al lado del hoyo roto",
"Si cede: se repara el tinaco. Si se raja o se descascara: se cambia.",
"Quién hace qué",
"Quién",
"Su parte",
"Quien dirige el proyecto",
"Decide, compra las piezas, toma las medidas y lleva el registro.",
"El encargado",
"Lo construye. Después cuida la toma y el tinaco.",
"Todos en la casa",
"Saben las dos posiciones de las llaves y cuándo cambiar. Todavía no beben agua de la pluma.",
"Lo que cambia en el día a día",
"Cuándo",
"Qué se hace",
"Arroyo bajito o sucio",
"La casa pasa a modo tinaco: V2 cerrada y V3 abierta.",
"Después de un aguacero",
"Se remueve la gravilla de arriba en la toma y se purga el prefiltro de bronce.",
"Las plumas pierden fuerza",
"Primero se chequean los filtros. Después se camina la línea buscando botes de agua.",
"Cada mes",
"Una foto del charco. Una lectura del manómetro.",
"Cada tres meses",
"Se abre el desagüe del tinaco y se bota el lodo.",
"Lo que puede enredar el proyecto",
"<b>La altura es un estimado.</b> Los datos del terreno son gruesos. Si el manómetro marca más de 85 libras con las plumas cerradas, el trabajo se para ahí hasta revisar el plan: el tubo de pared fina y los vasos de los filtros tienen su límite.",
"<b>El tinaco solo da unas 6 libras</b> sin la bomba. Por eso la fase 1 deja la ruta directa como el modo de todos los días.",
"<b>Plástico quemado por el sol.</b> Si el tinaco no pasa la prueba del dedo, la fase 1 necesita un tinaco nuevo, que es una compra más grande.",
"<b>Los nombres de las piezas cambian.</b> Los que salen aquí son los más comunes. Las fotos son el respaldo.",
"Lista de compras",
"<b>Hacen falta tres números antes de salir para la ferretería.</b>",
"El tamaño del tubo donde está el bote de agua, medido derecho de un lado al otro por fuera. También sirve cortar un anillito del tubo y llevarlo.",
"Los pasos del tinaco a los filtros. Un tubo de los que venden (19 pies) son unos 7 pasos.",
"La parte más ancha del hoyo roto del tinaco. La pieza de reparación tiene que taparlo.",
"Ancho por fuera",
"Se pide",
"27 mm, un chin más de 1 pulgada",
'3/4, "de tres cuartos"',
"33 mm, 1 5/16 de pulgada",
'1 pulgada, "de una pulgada"',
"48 mm, 1 7/8 de pulgada",
'1 1/2, "de pulgada y media"',
"60 mm, 2 3/8 de pulgada",
'2 pulgadas, "de dos pulgadas"',
"89 mm, 3 1/2 pulgadas",
'3 pulgadas, "de tres pulgadas"',
"La cinta métrica dio como 1 pulgada de ancho en el tubo del bote de agua, que puede ser tubo de 3/4. La lista dice 1 pulgada. Se cambia por el tamaño que salga al medir.",
"Para empezar en el mostrador",
"Lo amarillo es cómo pedirlo. Los nombres cambian de una ferretería a otra, por eso cada pieza tiene su foto, que se agranda al tocarla para enseñársela al dependiente. «Ver fotos» abre más. La casilla marcada indica que la pieza ya se compró, y se queda marcada en este celular.",
"Cómo se arma",
"Dos formas de usarlo",
"Directo de la loma",
"Desde el tinaco",
"Tinaco",
"V1",
"V2",
"V3",
"Prefiltro y filtros",
"de la loma",
"a la casa",
"<b>Un límite que hay que conocer antes de armar.</b> El tinaco está unos 15 pies más arriba que los filtros. Eso da más o menos 6 libras: una ducha floja, y puede que no alcance para empujar el agua por tres filtros de carbón. La loma da de 45 a 65 libras cuando la línea está sana. Sin bomba, pasar todo por el tinaco dejaría la presión peor que hoy. El bypass deja usar la presión de la loma y tener de todos modos un tinaco lleno en reserva.",
"Cómo arreglar el bote de agua",
P(1, "El agua se corta sacando la toma del charco. El pedazo dañado se corta con cortes derechos y se le lijan las rebabas."),
P(2, "Las puntas se limpian y se secan bien. Se pega un copling en cada punta y después el pedazo nuevo entre los dos, empujado hasta el fondo y con un cuarto de vuelta."),
P(3, "Se espera por lo menos 2 horas antes de volver a soltar el agua. De un día para otro es mejor. Si el tubo no se seca, se usa la unión de compresión: lleva gomas y no lleva pegamento."),
"Una toma para un arroyo que sube y baja",
P(1, "Con su tapa. No deja entrar hojas, y levantándola es como se le da mantenimiento al filtro."),
P(2, "Cubeta con hoyos de 1/4, enterrada en la parte más honda del charco. Un arroyo que se ve seco sigue moviendo agua por debajo, entre la gravilla, como muestran las flechas. Un filtro enterrado la sigue recogiendo. Un tubo acostado encima, no."),
P(3, "El mismo tubo de 3 pulgadas con hoyos que ya está ahí, forrado con malla plástica, con la punta abierta tapada y rodeado de gravilla lavada. La gravilla filtra; la malla es el respaldo."),
P(4, "La represita se remienda para que vuelva a hacer charco: cemento ligado con arena del arroyo, bien apretado en las grietas."),
P(5, "Tubo hacia la línea. Después de un aguacero se levanta la tapa y se remueve la gravilla de arriba. Esa es toda la limpieza."),
"Ningún filtro fabrica agua. Cuando el arroyo da menos de lo que gasta la casa, la única salida es el agua guardada, y ese es el trabajo del tinaco.",
"El tinaco, y por qué el hoyo de abajo es un problema",
P(1, "El agua entra por arriba por una boya, que cierra cuando el tinaco se llena."),
P(2, "Rebose cerca de arriba, apuntando lejos de la base y con malla en la punta."),
P(3, "Salida nueva con una llave de paso y una unión universal pegadas al tinaco. El tubo se apoya en blocks o se entierra. Un tubo rígido colgando de la pieza fue lo que arrancó la salida vieja."),
P(4, "La salida nueva se abre unas 4 pulgadas (10 cm) por encima del fondo. El lodo se asienta más abajo y ahí se queda."),
P(5, "Con el hoyo roto no se pelea: se baja de rango. Un adaptador de tanque más grande con su tapón lo convierte en el desagüe que se abre cada pocos meses para botar el lodo."),
"La preocupación por la salida de abajo tiene base: una salida en el mismo fondo se chupa todo lo que se asienta. Los tinacos vienen así de fábrica porque están hechos para el agua limpia del acueducto.",
"Cómo sella un adaptador de tanque: cuerpo con rosca y pestaña (a), junta de goma (b), pasa por la pared del tinaco (c), tuerca (d). La que sella es la goma. Se aprieta a mano y un cuarto de vuelta más. Ni pegamento ni silicón, porque a este plástico no se le pega nada.",
"<b>¿El tinaco todavía sirve?</b> Se aprieta duro con el dedo gordo cerca de la rotura. Si el plástico cede, está bien. Si se raja o se descascara, está quemado del sol y ninguna pieza va a aguantar.",
"<b>Si ningún adaptador tapa la rotura,</b> se le hace un sándwich: goma de tubo de neumático y una plaquita plana de plástico por dentro, lo mismo por fuera, cuatro tornillos de acero inoxidable atravesando y sellador de poliuretano en el medio.",
"Se restriega, se enjuaga con una taza de cloro en unas cuantas cubetas de agua, y se asienta en un piso llano y firme, sin nada con filo debajo.",
"Orden del trabajo",
"Reparación del bote de agua. Es lo que más rinde por menos cuartos.",
"Manómetro enroscado en una llave de manguera de la casa. Se apuntan dos lecturas: con todas las plumas cerradas y después con dos abiertas.",
"Cubeta de la toma armada y represita remendada.",
"Tinaco: limpieza, pieza del desagüe, salida nueva, boya y rebose.",
"Llaves del bypass y el tubo que baja a los filtros.",
None,  # sources line: built from the English by replacement in build.py
"Cerrar",
"Por qué",
"Sis\u00adte\u00adma",  # soft hyphens: a tab label may break onto two lines on a narrow phone
"Plan",
"Com\u00adpra",
"Armar",
"Vista de lado de la loma: el charco del arroyo arriba y el tubo bajando, pasando por un bote de agua y el tinaco hasta la casa",
"Dónde está cada parte",
"Vista de satélite. Los puntos vienen del GPS del celular, con un margen de 100 a 150 pies.",
"1. Toma",
"1 de dic. de 2026. Tubo de 3 pulgadas con hoyos, acostado en el charco.",
"El charco en enero de 2025",
"La represita aguantando el charco lleno.",
"2. Línea de arriba",
"Tees y una llave de paso cerrada cerca del comienzo de la línea.",
"3. El bote de agua",
"1 de dic. de 2026. Chorro saliendo de un hoyo en el tubo fino.",
"4. Salida del tinaco",
"1 de dic. de 2026. La pieza se arrancó de la pared.",
"5. Los filtros",
"Prefiltro de bronce a la derecha, tres vasos de filtro y el bypass por arriba.",
"Frente de la casa, diciembre de 2026.",
"Bomba Truper, agosto de 2024",
"Truper HIDR-1/2X24: bomba de 1/2 HP con tanque de 24 litros. Ya la quitaron.",
"Altura a lo largo de la línea",
"La toma está más o menos de 110 a 150 pies más arriba que la casa.",
"Terreno que escurre hacia la toma",
"Unas 700 tareas (110 acres), casi todo monte.",
"Vista de lado después de la fase 1: sin bote de agua y con el tinaco lleno y conectado",
"Diagrama de tubería con un bypass de tres llaves alrededor del tinaco",
"Tres pasos: cortar lo dañado, pegar dos coplings y un pedazo nuevo, esperar",
"Corte del arroyo: una cubeta llena de gravilla enterrada en el charco detrás de la represita, con el tubo saliendo por la represita",
"Corte del tinaco: entrada con boya, rebose, salida nueva por encima del fondo y desagüe en el hoyo viejo",
"Piezas del adaptador de tanque: cuerpo con pestaña, junta de goma, pared del tinaco y tuerca",
"Foto agrandada",
"Secciones",
]
SRC_REPL = [
("Rainfall normals for Villa Altagracia: ONAMET, published by the Ministerio de Agricultura (", "Lluvia normal de Villa Altagracia: ONAMET, publicado por el Ministerio de Agricultura ("),
(">table</a>", ">tabla</a>"),
("Terrain: NASA SRTM. Satellite imagery: Esri World Imagery. Positions: phone photo GPS and GPS tracks walked on Dec 4 and 5, 2026. Site photos: the family's own, 2024 to 2026. Part photos come from shop and maker listings found through Google Images (",
 "Terreno: NASA SRTM. Imagen de satélite: Esri World Imagery. Posiciones: GPS de las fotos del celular y recorridos con GPS hechos el 4 y el 5 de diciembre de 2026. Fotos del lugar: de la familia, 2024 a 2026. Las fotos de las piezas vienen de anuncios de tiendas y fabricantes encontrados con Google Imágenes ("),
(") and belong to them. Prepared Dec 2, 2026. Updated Dec 5.", ") y son de ellos. Preparado el 2 de diciembre de 2026. Actualizado el 5 de diciembre."),
]
# Buy list: group titles, then per item [technical name, why, quantity override]
LES = {"g": [
["Falta por comprar", "Para el próximo viaje a la ferretería."],
["Reparación del bote de agua", "Hecha el 4 de dic. Estas piezas ya se usaron."],
["Mejor toma", "Sale barato, y ataca el problema de que se tapa."],
["Reparar y conectar el tinaco", "Solo hace falta si el tinaco pasa la prueba del dedo."],
["Tubo del tinaco a los filtros", "La cantidad depende de los pasos contados."]],
"i": {
"f1": ["Llave de bola de PVC, de pegar, para la llave rota de la ladera", "Primero se mide: una cinta enrollada alrededor del tubo de al lado marca unas 3.3 pulgadas (8.4 cm) si es de 3/4, y unas 4.1 pulgadas (10.5 cm) si es de 1 pulgada. Si es de 1 pulgada, se pide «de una pulgada». La de unión universal es la mejor compra: después se cambia sin cortar el tubo."],
"f2": ["Coplings de PVC de presión, de la misma medida", "Uno a cada lado de la llave nueva. Si el tubo es de 1 pulgada, el de repuesto del 4 de dic. cubre uno."],
"f3": ["Un pedazo del mismo tubo", "Para los dos pedacitos de la llave nueva. Si el tubo es de 1 pulgada, el que sobró el 4 de dic. sirve.", "como 1 pie"],
"a1": ["Acople liso de PVC para presión, 1 pulgada", "Dos para la reparación y uno de repuesto. También le dicen cople o unión lisa."],
"a2": ["Tubo de PVC de presión (SCH 40), 1 pulgada, un tubo entero", "19 pies. El bote de agua necesita un pie; lo demás se usa en el tinaco."],
"a3": ["Cemento solvente para PVC, lata pequeña", "También lo venden como cemento PVC. Tiene que ser una lata nueva; el pegamento viejo se pone espeso y no pega."],
"a4": ["Sierra de arco para metal, o una hoja nueva", "Y una hoja de papel de lija: una lija."],
"a5": ["Unión de compresión, 1 pulgada, de respaldo", "Para un tubo que no se deja secar. Sella con gomas."],
"a6": ["Unión universal, 1 pulgada, opcional", "Deja abrir la línea más adelante sin cortar."],
"b1": ["Cubeta plástica de 5 galones con tapa", "Para el filtro de la toma. Cualquier cubeta plástica limpia. Falta conseguirla: en una tienda de pintura o en un colmado casi siempre hay vacías."],
"b2": ["Malla plástica fina, como una yarda", "Plástica o de fibra de vidrio. La de metal se pudre en una temporada."],
"b3": ["Cintillos plásticos negros, una funda", "Los negros aguantan el sol. Sujetan la malla."],
"b4": ["Tapón de PVC, 3 pulgadas", "Tapa la punta abierta del tubo con hoyos, para que el agua tenga que entrar por los hoyos."],
"b5": ["Broca de 1/4 de pulgada", "Para los hoyos de la cubeta. Si el encargado tiene una, no hace falta."],
"b6": ["Cemento gris, una funda", "Para remendar la represita y que vuelva a hacer charco."],
"c1": ["Adaptador de tanque (pasamuros), 1 pulgada", "También le dicen conector o flange para tinaco. Uno para la salida nueva y otro para el rebose."],
"c2": ["Adaptador de tanque que tape la rotura", "Para el hoyo viejo. Lleva un tapón de rosca que le sirva: un tapón roscado."],
"c3": ["Sierra copa del tamaño del adaptador de 1 pulgada", "En la ferretería se le arrima el cuello con rosca del adaptador. Tiene que pasar justo."],
"c4": ["Válvula de flotador", "Casi siempre le dicen la boya. Cierra la entrada cuando el tinaco se llena."],
"c5": ["Válvula de bola de PVC, 1 pulgada", "También le dicen llave de paso. Tres para el bypass y una en la salida del tinaco."],
"c6": ["Tee de PVC, 1 pulgada", "Las dos uniones del diagrama."],
"c7": ["Adaptador macho con rosca, 1 pulgada", "Une el tubo pegado con todo lo que lleva rosca: adaptadores de tanque, llaves y filtros."],
"c8": ["Codos de 90 grados, 1 pulgada", "Dos más de 45 si la ruta dobla suave: codos de 45."],
"c9": ["Unión universal, 1 pulgada", "Una en el tinaco y otra antes de los filtros."],
"c10": ["Cinta de teflón", "Cada rosca lleva de 6 a 8 vueltas."],
"c11": ["Sellador de silicona transparente, comprado en lugar del de poliuretano", "Comprado el 3 de dic. Solo para el parche con tornillos, si ningún adaptador tapa la rotura. Sirve de junta debajo de los tornillos, no de pegamento."],
"d1": ["Tubo de PVC de presión, 1 pulgada", "Aquí no se usa manguera de jardín. Ahoga el agua y después dejaría la bomba sin agua.", "pasos ÷ 7, más 1"],
"d2": ["Acople liso de PVC, 1 pulgada", "Una unión por cada tubo.", "1 por tubo"],
"d3": ["Adaptador para la entrada del prefiltro", "Al dependiente hay que enseñarle la foto del prefiltro de bronce. Las roscas cambian de tamaño."],
"e1": ["Manómetro de agua de 150 libras (psi), con rosca de 1/4", "El de marca Brown que se vio el 3 de dic. Se monta en la línea antes de los filtros con las piezas de abajo."],
"e3": ["Bushing reductor, de 1 pulgada a 1/4", "Muchas veces se arma con dos piezas: de 1 a 1/2 y de 1/2 a 1/4. En el mostrador se le enrosca el manómetro para probar que entra bien."],
"e4": ["Adaptador hembra con rosca, 1 pulgada, y una tee más", "La tee va en la línea justo antes de los filtros. El adaptador se pega en la boca del lado y ahí se enrosca el bushing.", "x1 de cada uno"],
"e2": ["Cartucho de sedimento, 10 pulgadas, 5 micras", "Vaso 2, después del de 20 micras. El de carbón se queda en el vaso 3, solo para el sabor. Mismo precio en Ochoa, y ahí también se revisan las micras."],
"e5": ["Cartucho de sedimento, 10 pulgadas, 20 micras", "Vaso 1, al lado del prefiltro de bronce. RD$78.59 (US$1.27) cada uno en Ferretería Ochoa. El anuncio no dice las micras, así que se revisan en el mostrador. <a href=\"https://cmiano1.github.io/Dominican-House/water/work.html#station\">Cómo quedan los filtros</a>"],
}}

# Strings added or changed after the first build (Dec 3, 2026). Keyed by the English text; these win over the ordered list above.
_W = 'https://cmiano1.github.io/Dominican-House/water/work.html'
ES_NEW = {
'<a class="go" href="%s">Work guide: the five jobs, step by step</a>' % _W:
 '<a class="go" href="%s">Guía de trabajo: los cinco trabajos, paso a paso</a>' % _W,
'This section is the overview. The <a href="%s">work guide</a> takes each job step by step, with a check after every step.' % _W:
 'Esta parte es el resumen. La <a href="%s">guía de trabajo</a> lleva cada trabajo paso a paso, con una revisión después de cada paso.' % _W,
"The gauge ahead of the filters reads 30 psi or more with two taps open, and filters last weeks between changes.":
 "El manómetro antes de los filtros marca 30 libras o más con dos plumas abiertas, y los filtros duran semanas entre un cambio y otro.",
"Gauge ahead of the filters, all taps closed":
 "Manómetro antes de los filtros, con todas las plumas cerradas",
"Gauge mounted in the line ahead of the filters, once it is bought. Two readings written down: all taps closed, then two taps open.":
 "Manómetro montado en la línea antes de los filtros, cuando se compre. Se apuntan dos lecturas: con todas las plumas cerradas y después con dos abiertas.",
"<b>If no fitting covers the tear,</b> the fix is a sandwich: inner-tube rubber and a flat plastic plate inside, the same outside, four stainless bolts through, sealant between. The clear silicone bought on Dec 3 does that job, because the bolts do the holding.":
 "<b>Si ningún adaptador tapa la rotura,</b> se le hace un sándwich: goma de tubo de neumático y una plaquita plana de plástico por dentro, lo mismo por fuera, cuatro tornillos de acero inoxidable atravesando y sellador en el medio. El silicón transparente que se compró el 3 de dic. sirve para eso, porque los que aguantan son los tornillos.",
"<b>After the Dec 3 trip.</b> The bucket and a hose-thread gauge were not found. Clear silicone was bought in place of the polyurethane sealant. The gauge now goes in the line ahead of the filters, which needs three small pieces, listed in the last group.":
 "<b>Después del viaje del 3 de dic.</b> No aparecieron la cubeta ni un manómetro con rosca de manguera. Se compró silicón transparente en lugar del sellador de poliuretano. El manómetro ahora va en la línea antes de los filtros, y para eso hacen falta tres piezas pequeñas que están en el último grupo.",
}

# Dec 4, 2026: leak repaired, intake screened, line walked part by part
ES_NEW.update({
P(1, "Intake in the stream", DX('station:1')): P(1, "Toma en el arroyo", DX('station:1')),
P(2, "Upper line, 3 in stepping down", DX('station:2')): P(2, "Línea de arriba, de 3 pulgadas y bajando", DX('station:2')),
P(3, "Leak in the 1 in pipe", DX('station:3')): P(3, "Bote de agua en el tubo de 1 pulgada", DX('station:3')),
P(4, "Tinaco", DX('station:4')): P(4, "Tinaco", DX('station:4')),
P(5, "Filters and house", DX('station:5')): P(5, "Filtros y casa", DX('station:5')),
"<b>Update, Dec 4.</b> The leak is repaired: the damaged piece was cut out and a new one glued in with couplings, and water reaches the house. The inlet pipe at the stream has its mesh and its cap. The walk up the hill also mapped the line part by part and turned up an open side stub by the intake, which gets capped on the next trip.":
 "<b>Novedades del 4 de dic.</b> El bote de agua está arreglado: se cortó el pedazo dañado y se pegó uno nuevo con coplings, y a la casa le llega agua. El tubo de la toma en el arroyo ya tiene su malla y su tapón. En la subida también se recorrió la línea parte por parte y apareció un tubito abierto junto a la toma, que se tapa en la próxima subida.",
'<a href="#line">The line from the stream down</a><br><a href="%s">Where each job stands</a>' % _W:
 '<a href="#line">La línea desde el arroyo para abajo</a><br><a href="%s">Cómo va cada trabajo</a>' % _W,
"<b>Pressure</b>Comes from height or from a pump. The stream sits 115 to 150 ft above the house, so the height is there. A leak wasted it until Dec 4. A long thin pipe still does.":
 "<b>Presión</b>Viene de la altura o de una bomba. El arroyo está de 115 a 150 pies más arriba que la casa, así que altura hay. Un bote de agua la desperdició hasta el 4 de dic. Un tubo largo y fino la sigue desperdiciando.",
"Until Dec 4, a hole near the top of the line dumped water on the ground. What remains: the last 1,500 ft or so runs in pipe about 1 in wide, and an open side stub by the intake lets water out.":
 "Hasta el 4 de dic., un hoyo cerca del comienzo de la línea botaba el agua al suelo. Lo que queda: los últimos 1,500 pies, más o menos, van en un tubo de como 1 pulgada, y por un tubito abierto junto a la toma se bota agua.",
'Leak repair ' + DX('job:leak') + '<br>Cap on the side stub <span class="chip p1">phase 1</span><br>Pressure reading, then bigger pipe or the pump <span class="chip p2">phase 2</span>':
 'Tapar el bote de agua ' + DX('job:leak') + '<br>Tapón en el tubito abierto <span class="chip p1">fase 1</span><br>Lectura de presión, y después tubo más gordo o la bomba <span class="chip p2">fase 2</span>',
'<span class="pin">1</span>Intake ' + DX('station:1'): '<span class="pin">1</span>Toma ' + DX('station:1'),
"A 3 in pipe with half-inch holes, lying in the pool behind a small dam. Since Dec 4 it is wrapped in mesh with its end capped. The pool was nearly dry on Dec 1 and running again after rain on Dec 4.":
 "Un tubo de 3 pulgadas con hoyos de media pulgada, acostado en el charco detrás de una represita. Desde el 4 de dic. está forrado con malla y con la punta tapada. El charco estaba casi seco el 1 de dic. y el 4 volvió a correr después de la lluvia.",
'<span class="pin">2</span>Upper line ' + DX('station:2'): '<span class="pin">2</span>Línea de arriba ' + DX('station:2'),
"3 in pipe stepping down to 2 in, then 1 1/2 in, with a shutoff valve, a capped cleanout and a small drain tap along the way. It was walked part by part on Dec 4; the list is further down.":
 "Tubo de 3 pulgadas que baja a 2 y después a pulgada y media, con una llave de paso, un registro con tapón y una llavecita de desagüe en el camino. Se recorrió parte por parte el 4 de dic.; la lista está más abajo.",
"Answered Dec 4: the second pipe lying alongside is a spare length, not part of the system.":
 "Aclarado el 4 de dic.: el segundo tubo que estaba al lado es un pedazo de repuesto, no es parte del sistema.",
'Shutoff valve <span class="chip ok">found Dec 4</span>': 'Llave de paso <span class="chip ok">apareció el 4 de dic.</span>',
"A ball valve with a blue lever on the pipe just below the intake. Closing it turns the water off for any work on the hill. Lever along the pipe is open, lever across is closed.":
 "Una llave de bola de palanca azul en el tubo, un chin más abajo de la toma. Cerrándola se corta el agua para cualquier trabajo en la loma. Palanca a lo largo del tubo es abierta; palanca atravesada es cerrada.",
'Open side stub <span class="chip bad">cap it next</span>': 'Tubito abierto <span class="chip bad">lo próximo: taparlo</span>',
"Where the pipe crosses the stream bed, a short branch steps down to a thin open tube and lets water out. A branch jammed into it on Dec 4 holds for now. A glued cap replaces it on the next trip.":
 "Donde el tubo cruza el arroyo sale a un lado un ramalito que se va achicando hasta un tubito abierto, y por ahí se bota agua. La rama que se le metió a presión el 4 de dic. aguanta por ahora. En la próxima subida se cambia por un tapón pegado.",
'Reducer and drain tap <span class="chip ok">working</span>': 'Reducción y llavecita de desagüe <span class="chip ok">funciona</span>',
"The 1 1/2 in pipe steps down to about 1 in here, about 300 ft above the leak repair. The small tap on the tee leads nowhere: opening it only lets water out, so it stays closed. It can drain the upper line.":
 "Aquí el tubo de pulgada y media baja a como 1 pulgada, unos 300 pies más arriba del arreglo del bote. La llavecita de la tee no va a ningún sitio: abrirla solo bota agua, así que se queda cerrada. Sirve para vaciar la parte de arriba de la línea.",
'Older tape repair <span class="chip ok">watch it</span>': 'Arreglo viejo con cinta <span class="chip ok">echarle un ojo</span>',
"A wrap of black tape about 14 in long on the 1 1/2 in pipe, just above the reducer. It was there before this trip and nobody knows its story. It gets a look for drips on every trip up.":
 "Un forro de cinta negra de unas 14 pulgadas de largo en el tubo de pulgada y media, un chin más arriba de la reducción. Ya estaba desde antes de este viaje y nadie sabe su historia. Se le echa un ojo por si gotea en cada subida.",
'<span class="pin">3</span>Leak ' + DX('station:3'): '<span class="pin">3</span>Bote de agua ' + DX('station:3'),
'<span class="pin">4</span>Tinaco ' + DX('station:4'): '<span class="pin">4</span>Tinaco ' + DX('station:4'),
'<span class="pin">5</span>Filters and house ' + DX('station:5'): '<span class="pin">5</span>Filtros y casa ' + DX('station:5'),
"A hole about 1/2 in across on top of the 1 in pipe, about 410 ft below the intake, threw a jet 3 to 6 ft high. On Dec 4 the damaged piece was cut out and a new one glued in with two couplings.":
 "Un hoyo como de 1/2 pulgada en la parte de arriba del tubo de 1 pulgada, unos 410 pies más abajo de la toma, tiraba un chorro de 3 a 6 pies de alto. El 4 de dic. se cortó el pedazo dañado y se pegó uno nuevo con dos coplings.",
"Still to do: a photo of the finished repair and a dry-finger check of its joints.":
 "Falta: una foto del arreglo terminado y pasarle un dedo seco a las uniones.",
"The line from the stream down": "La línea desde el arroyo para abajo",
"Walked with a GPS track and photos on Dec 4. In order, from the pool to the house:":
 "Recorrida con GPS y fotos el 4 de dic. En orden, del charco a la casa:",
"<b>Inlet pipe in the pool.</b> 3 in, drilled, wrapped in mesh, end capped.":
 "<b>Tubo de la toma en el charco.</b> De 3 pulgadas, con hoyos, forrado con malla y con la punta tapada.",
"<b>Shutoff valve.</b> Blue lever. Closed for any work on the hill.":
 "<b>Llave de paso.</b> De palanca azul. Se cierra para cualquier trabajo en la loma.",
'<b>Stream crossing and the open side stub.</b> The stub lets water out. Plugged with a branch for now. <span class="chip bad">cap it next</span>':
 '<b>Cruce del arroyo y el tubito abierto.</b> Por el tubito se bota agua. Por ahora está tapado con una rama. <span class="chip bad">lo próximo: taparlo</span>',
"<b>Cleanout tee.</b> A side opening closed with a threaded plug.":
 "<b>Tee de registro.</b> Una boca al lado, cerrada con un tapón de rosca.",
"<b>1 1/2 in pipe, thin wall.</b> Printed SDR 41, rated 100 psi, which is plenty this close to the top of the line. An older wrap of black tape sits on it, probably over a crack someone patched.":
 "<b>Tubo de pulgada y media, de pared fina.</b> Marcado SDR 41, de 100 libras, que sobra tan cerca del comienzo de la línea. Tiene un forro viejo de cinta negra, lo más seguro encima de una rajadura que alguien remendó.",
"<b>Reducer and drain tap.</b> The line steps down to about 1 in. The tap leads nowhere and stays closed.":
 "<b>Reducción y llavecita de desagüe.</b> La línea baja a como 1 pulgada. La llavecita no va a ningún sitio y se queda cerrada.",
'<b>1 in pipe down the hill.</b> About 300 ft below the reducer is the leak repair. ' + DX('job:leak'):
 '<b>Tubo de 1 pulgada loma abajo.</b> Unos 300 pies más abajo de la reducción está el arreglo del bote de agua. ' + DX('job:leak'),
"<b>Tinaco.</b> About 1,000 ft further on. Offline. A garden hose carries the water on from here.":
 "<b>Tinaco.</b> Unos 1,000 pies más adelante. Fuera de servicio. De aquí en adelante el agua sigue por una manguera de jardín.",
"<b>Filters and house.</b> About 140 ft on from the tinaco.":
 "<b>Filtros y casa.</b> Unos 140 pies más adelante del tinaco.",
"Distances are straight lines between GPS positions, good to about 150 ft under the trees. The pipe itself is longer.":
 "Las distancias son en línea recta entre posiciones de GPS, que debajo de los árboles fallan hasta por 150 pies. El tubo en sí es más largo.",
"Height along the line. The intake sits roughly 115 to 150 ft above the house, worth about 50 to 64 psi with the taps closed. Terrain data and a GPS track walked on Dec 4 agree on that range. A gauge reading at the house is what settles it.":
 "Altura a lo largo de la línea. La toma está más o menos de 115 a 150 pies más arriba que la casa, lo que da de 50 a 64 libras de presión (psi) con las plumas cerradas. Los datos del terreno y un recorrido con GPS hecho el 4 de dic. coinciden en ese rango. Lo que manda es lo que marque el manómetro en la casa.",
"So far": "Hasta ahora",
"Dec 4: leak repaired; inlet pipe wrapped in mesh and capped. Next: a cap on the open side stub by the intake.":
 "4 de dic.: bote de agua arreglado; tubo de la toma forrado con malla y tapado. Lo próximo: un tapón en el tubito abierto junto a la toma.",
"<b>The height is an estimate.</b> Terrain data and the Dec 4 GPS track agree on 115 to 150 ft, but neither is a measurement. If the gauge reads above 85 psi with taps closed, work stops there until the plan is checked: the pipe and the filter housings have limits.":
 "<b>La altura es un estimado.</b> Los datos del terreno y el recorrido con GPS del 4 de dic. coinciden en 115 a 150 pies, pero ninguno de los dos es una medición. Si el manómetro marca más de 85 libras con las plumas cerradas, el trabajo se para ahí hasta revisar el plan: el tubo y los vasos de los filtros tienen su límite.",
"<b>Two numbers are still needed before the next trip to the store.</b>":
 "<b>Todavía hacen falta dos números antes del próximo viaje a la ferretería.</b>",
"Settled on Dec 4: the pipe at the leak is 1 in, and the 1 in parts fit. Higher up, the line is 1 1/2 in down to a reducer about 300 ft above the repair.":
 "Aclarado el 4 de dic.: el tubo donde estaba el bote de agua es de 1 pulgada, y las piezas de 1 pulgada le sirvieron. Más arriba la línea es de pulgada y media, hasta una reducción que está unos 300 pies más arriba del arreglo.",
'<b>After Dec 4.</b> The leak repair parts are used, and the leftover 1 in pipe goes to the tinaco. New on the list: two small PVC caps for the open side stub by the intake, in the "Better intake" group.':
 '<b>Después del 4 de dic.</b> Las piezas del arreglo del bote ya se usaron, y el tubo de 1 pulgada que sobró va para el tinaco. Nuevo en la lista: dos tapones chiquitos de PVC para el tubito abierto junto a la toma, en el grupo "Mejor toma".',
"<b>One limit to know before building.</b> The tinaco sits about 15 ft above the filters. That is roughly 6 psi: a slow shower, and maybe not enough to push through three carbon filters. The hillside gives roughly 50 to 64 psi when the line is sound. Without a pump, sending everything through the tinaco would make pressure worse than today. The bypass keeps hill pressure and still leaves a full tank standing by.":
 "<b>Un límite que hay que conocer antes de armar.</b> El tinaco está unos 15 pies más arriba que los filtros. Eso da más o menos 6 libras: una ducha floja, y puede que no alcance para empujar el agua por tres filtros de carbón. La loma da de 50 a 64 libras cuando la línea está sana. Sin bomba, pasar todo por el tinaco dejaría la presión peor que hoy. El bypass deja usar la presión de la loma y tener de todos modos un tinaco lleno en reserva.",
P(1, "The flow is stopped at the blue-lever valve by the intake. The damaged piece is cut out with square cuts and the burrs sanded off."):
 P(1, "El agua se corta en la llave de palanca azul junto a la toma. El pedazo dañado se corta con cortes derechos y se le lijan las rebabas."),
"Done on Dec 4, on the 1 in pipe about 410 ft below the intake.":
 "Hecho el 4 de dic., en el tubo de 1 pulgada, unos 410 pies más abajo de la toma.",
P(3, "The existing drilled 3 in pipe, wrapped in plastic mesh with its open end capped, as it has been since Dec 4, and packed in washed gravel. The gravel filters; the mesh is the backup."):
 P(3, "El mismo tubo de 3 pulgadas con hoyos que ya está ahí, forrado con malla plástica y con la punta abierta tapada, como está desde el 4 de dic., y rodeado de gravilla lavada. La gravilla filtra; la malla es el respaldo."),
"Leak repair. Done Dec 4.": "Reparación del bote de agua. Hecho el 4 de dic.",
"Cap on the open side stub by the intake. Next trip up.": "Tapón en el tubito abierto junto a la toma. En la próxima subida.",
"Dec 4, 2026. The drilled pipe wrapped in mesh, end capped.": "4 de dic. de 2026. El tubo con hoyos forrado con malla y con la punta tapada.",
"Shutoff valve": "Llave de paso",
"Dec 4, 2026. Ball valve with a blue lever, just below the intake.": "4 de dic. de 2026. Llave de bola de palanca azul, un chin más abajo de la toma.",
"Open side stub": "Tubito abierto",
"Dec 4, 2026. A branch that steps down to a thin open tube.": "4 de dic. de 2026. Un ramalito que se va achicando hasta un tubito abierto.",
"Reducer and drain tap": "Reducción y llavecita de desagüe",
"Dec 4, 2026. The 1 1/2 in pipe steps down, then a tee with a small tap.": "4 de dic. de 2026. El tubo de pulgada y media se achica, y después hay una tee con una llavecita.",
"Older tape repair": "Arreglo viejo con cinta",
"Dec 4, 2026. Black tape wrap on the 1 1/2 in pipe.": "4 de dic. de 2026. Forro de cinta negra en el tubo de pulgada y media.",
"Intake roughly 115 to 150 ft above the house.": "La toma está más o menos de 115 a 150 pies más arriba que la casa.",
})

# Dec 4, 2026: drinking water research, phase 3 now a gravity purifier
_D = 'https://cmiano1.github.io/Dominican-House/water/drinking.html'
ES_NEW.update({
'<a class="go" href="%s">Drinking water: the options, explained</a>' % _D:
 '<a class="go" href="%s">Agua de tomar: las opciones, explicadas</a>' % _D,
'A gravity purifier in the kitchen for all drinking water <span class="chip p3">phase 3</span><br>Until then, the house drinks bottled or boiled water.':
 'Un purificador por gravedad en la cocina para toda el agua de tomar <span class="chip p3">fase 3</span><br>Mientras tanto, en la casa se toma agua de botellón o hervida.',
'A gravity purifier in the kitchen makes all drinking, cooking and ice water. Taps get "not for drinking" labels, and botellones stay as backup. Cattle stay out of the last few hundred feet above the intake. <a href="%s">Why this option</a>' % _D:
 'Un purificador por gravedad en la cocina da toda el agua para tomar, cocinar y hacer hielo. Las plumas llevan letreros de "no para tomar" y los botellones quedan de respaldo. El ganado se mantiene fuera de los últimos cientos de pies arriba de la toma. <a href="%s">Por qué esta opción</a>' % _D,
'Safe drinking water with no power or pressure needed, and one simple rule: nothing from the tap in a mouth or an ice tray.':
 'Agua segura para tomar sin necesitar luz ni presión, y una sola regla: nada de la pluma va a la boca ni a la cubeta de hielo.',
'E. coli tests of the purifier water come back clean on every visit.':
 'Las pruebas de E. coli del agua del purificador salen limpias en cada visita.',
})

# Dec 5, 2026: the rule moves to phase 1, three valve positions, D1 filter station, D2 measurements,
# roles and routines live on the work guide, status line in the hero, shorter "How it goes together".
_L = lambda a, t: '<a href="%s%s">%s</a>' % (_W, a, t)
ES_NEW.update({
DX('status') + ' ' + _L('#log', 'Day-by-day log'):
 DX('status') + ' ' + _L('#log', 'Lo hecho, día por día'),
'Side view of the hillside: stream pool at the top, pipe running downhill past the leak repair and the offline tinaco to the house':
 'Vista de lado de la loma: el charco del arroyo arriba y el tubo bajando, pasando por el arreglo del bote de agua y el tinaco fuera de servicio, hasta la casa',
# Why change it
'Gravel screen at the intake, then a 20 µm and a 5 µm sediment cartridge ahead of the carbon, which stays for taste only <span class="chip p1">phase 1</span><br>' + _L('#station', 'Filter station setup'):
 'Filtro de gravilla en la toma, y después un cartucho de sedimento de 20 micras y uno de 5 micras antes del de carbón, que se queda solo para el sabor <span class="chip p1">fase 1</span><br>' + _L('#station', 'Cómo quedan los filtros'),
'Nothing from the tap goes in a mouth or an ice tray, and labels on the taps and the freezer say so <span class="chip p1">now</span><br>A gravity purifier in the kitchen for all drinking water <span class="chip p3">phase 3</span><br>Until the purifier arrives, drinking, coffee, cooking and ice water come from botellones, or the water is boiled.':
 'Nada de la pluma va a la boca ni a la bandeja de hielo, y los letreros en las plumas y en el congelador lo dicen <span class="chip p1">ahora</span><br>Un purificador por gravedad en la cocina para toda el agua de tomar <span class="chip p3">fase 3</span><br>Hasta que llegue el purificador, el agua para tomar, el café, cocinar y el hielo sale de botellón, o se hierve.',
# The system today
'A brass pre-filter, then three housings holding carbon cartridges, on the outside wall. Everything in the house and yard shares this one line. Phase 1 puts a 20 µm and a 5 µm sediment cartridge in the first two housings. ' + _L('#station', 'Filter station setup'):
 'Un prefiltro de bronce y después tres vasos de filtro con cartuchos de carbón, en la pared de afuera. Todo lo de la casa y el patio sale de esta misma línea. En la fase 1, los dos primeros vasos pasan a llevar un cartucho de sedimento de 20 micras y uno de 5 micras. ' + _L('#station', 'Cómo quedan los filtros'),
'Seven more photos from the line and the house': 'Siete fotos más de la línea y de la casa',
# The plan
'The rule': 'La regla',
'<b>Nothing from the tap goes in a mouth or an ice tray.</b> Until the purifier arrives, drinking, coffee, cooking and ice water come from botellones, or the water is boiled. Each tap gets a label, <b lang="es">NO PARA TOMAR NI PARA HIELO</b>, and the freezer one that says <b lang="es">HIELO SOLO CON AGUA DE BOTELLÓN</b>.':
 '<b>Nada de la pluma va a la boca ni a la bandeja de hielo.</b> Hasta que llegue el purificador, el agua para tomar, el café, cocinar y el hielo sale de botellón, o se hierve. Cada pluma lleva un letrero, <b lang="es">NO PARA TOMAR NI PARA HIELO</b>, y el congelador uno que dice <b lang="es">HIELO SOLO CON AGUA DE BOTELLÓN</b>.',
'The leak gets sealed. A gravel intake goes in and the dam gets patched. The tinaco is repaired and connected on a bypass. A 20 µm and a 5 µm sediment cartridge go ahead of the carbon in the filters. ' + _L('#station', 'Filter station setup'):
 'Se tapa el bote de agua. Se arma la toma con gravilla y se remienda la represita. Se repara el tinaco y se conecta con un bypass. En los filtros, un cartucho de sedimento de 20 micras y uno de 5 micras van antes del de carbón. ' + _L('#station', 'Cómo quedan los filtros'),
'Stronger taps. A full tank standing by for dry or muddy days. Valves to learn: three positions for everyday life (normal, stream low, stream muddy) and one for repairs.':
 'Más presión en las plumas. Un tinaco lleno en reserva para los días de seca o de agua sucia. Llaves que hay que aprenderse: tres posiciones para el día a día (normal, arroyo bajito, arroyo sucio) y una para arreglos.',
'The gauge ahead of the filters reads 30 psi or more with two taps open, and filters last weeks between changes. The labels are up, and ice comes only from botellón water.':
 'El manómetro antes de los filtros marca 30 libras o más con dos plumas abiertas, y los filtros duran semanas entre un cambio y otro. Los letreros están puestos, y el hielo sale solo de agua de botellón.',
'A gravity purifier is bought for the kitchen, and it makes all drinking, cooking and ice water. A fence keeps cattle out of the last few hundred feet above the intake. <a href="%s#plan">The drinking water plan</a>' % _D:
 'Se compra un purificador por gravedad para la cocina, que da toda el agua para tomar, cocinar y hacer hielo. Una cerca mantiene el ganado fuera de los últimos cientos de pies arriba de la toma. <a href="%s#plan">El plan del agua de tomar</a>' % _D,
'Safe drinking water with no power or pressure needed. Botellones stay as the backup.':
 'Agua segura para tomar, sin necesitar luz ni presión. Los botellones quedan de respaldo.',
'<b>Pressure, all taps closed:</b> the true height of the stream above the house, about 23 ft for every 10 psi. Above 85 psi, work stops until the plan is checked: the pipe and the filter housings have limits.':
 '<b>Presión, con todas las plumas cerradas:</b> la altura real del arroyo sobre la casa, unos 23 pies por cada 10 libras. Por encima de 85 libras, el trabajo se para hasta revisar el plan: el tubo y los vasos de los filtros tienen su límite.',
'<b>Pressure, two taps open:</b> above 30 psi, the pipe is fine. Below 15, the lower pipe is the choke, and the answer is bigger pipe or the pump.':
 '<b>Presión, con dos plumas abiertas:</b> por encima de 30 libras, el tubo está bien. Por debajo de 15, el tubo de abajo es el que ahoga la línea, y toca ponerlo más gordo o apoyarse en la bomba.',
'<b>Line supply:</b> under 2.5 minutes for the 5 gallon bucket means the line keeps the tank full.':
 '<b>Agua que trae la línea:</b> menos de 2 minutos y medio para la cubeta de 5 galones quiere decir que la línea mantiene el tinaco lleno.',
'<b>Kitchen tap flow,</b> in gallons per minute: the baseline for every later change.':
 '<b>Chorro de la pluma de la cocina,</b> en galones por minuto: la base para comparar cada cambio que venga después.',
'<b>Thumb test,</b> pressed hard beside the torn hole in the tinaco: plastic that flexes can be repaired; plastic that cracks or flakes means a new tank.':
 '<b>Prueba del dedo,</b> apretando duro al lado del hoyo roto del tinaco: si el plástico cede, se puede reparar; si se raja o se descascara, hace falta un tinaco nuevo.',
"Pressure, line supply and kitchen tap flow are measured the same way every time, as the work guide's " + _L('#record', 'record') + ' explains. Every number goes in the paper log on the wall by the filters.':
 'La presión, el agua que trae la línea y el chorro de la pluma de la cocina se miden siempre igual, como explica el ' + _L('#record', 'registro') + ' de la guía de trabajo. Cada número se apunta en la hoja de registro de la pared de los filtros.',
'The pressure readings start once the gauge is in.':
 'Las lecturas de presión empiezan cuando esté puesto el manómetro.',
'Everyone at the house follows the rule and knows the three everyday valve positions. The groundskeeper builds phase 1 and keeps up the routines, and the project lead (Chris) decides, buys the parts and checks each job. ' + _L('#roles', 'Who does what, in full'):
 'Todos en la casa siguen la regla y se saben las tres posiciones de las llaves para el día a día. El encargado arma la fase 1 y lleva las rutinas, y quien dirige el proyecto (Chris) decide, compra las piezas y revisa cada trabajo. ' + _L('#roles', 'Quién hace qué, completo'),
"The upkeep is small and mostly the groundskeeper's: the intake gravel after heavy rain, a monthly check written in the log by the filters, and a tinaco flush every three months. " + _L('#routines', 'All the routines'):
 'El mantenimiento es poco y casi todo le toca al encargado: la gravilla de la toma después de un aguacero, una revisión cada mes apuntada en la hoja de los filtros, y botar el lodo del tinaco cada tres meses. ' + _L('#routines', 'Todas las rutinas'),
'<b>The height is an estimate.</b> Terrain data and the Dec 4 GPS track agree on 115 to 150 ft, but neither is a measurement. The first gauge reading settles it.':
 '<b>La altura es un estimado.</b> Los datos del terreno y el recorrido con GPS del 4 de dic. coinciden en 115 a 150 pies, pero ninguno de los dos es una medición. La primera lectura del manómetro lo aclara.',
# Buy list
'Already bought': 'Ya comprado',
'Pipe sizes by outside width': 'Medidas del tubo por el ancho de afuera',
'Sources and credits': 'Fuentes y créditos',
# How it goes together
'Three positions for everyday life (normal, stream low, stream muddy) and one for repairs. Never V2 and V3 open at the same time. ' + _L('#test-s4', 'The valve card'):
 'Tres posiciones para el día a día (normal, arroyo bajito, arroyo sucio) y una para arreglos. Nunca la V2 y la V3 abiertas a la vez. ' + _L('#test-s4', 'La tarjeta de las llaves'),
'The tinaco sits only about 15 ft above the filters, roughly 6 psi, while the hill gives 50 to 64 psi. That is why the tank sits beside the line and the house runs direct on normal days.':
 'El tinaco está solo unos 15 pies más arriba que los filtros, más o menos 6 libras, mientras que la loma da de 50 a 64 libras. Por eso el tinaco va al lado de la línea, y la casa va en directo los días normales.',
'<b>The leak.</b> ' + DX('job-lead:leak') + ' the damaged piece was cut out and a new one glued in with two couplings. Left: a photo and a dry-finger check of the joints. ' + _L('#leak', 'Job 1, step by step'):
 '<b>El bote de agua.</b> ' + DX('job-lead:leak') + ' se cortó el pedazo dañado y se pegó uno nuevo con dos coplings. Falta: una foto y pasarle un dedo seco a las uniones. ' + _L('#leak', 'Trabajo 1, paso a paso'),
'<b>The intake.</b> A lidded bucket with 1/4 in holes, buried in the deepest spot of the pool and packed with washed gravel, keeps collecting water when the stream runs low. The dam gets patched, and the open side stub a glued cap. ' + _L('#intake', 'Job 2, step by step'):
 '<b>La toma.</b> Una cubeta con tapa y hoyos de 1/4, enterrada en la parte más honda del charco y llena de gravilla lavada, sigue recogiendo agua cuando el arroyo está bajito. Se remienda la represita, y al tubito abierto se le pega un tapón. ' + _L('#intake', 'Trabajo 2, paso a paso'),
'<b>The tinaco.</b> When the stream gives less than the house uses, stored water is the only answer. The torn hole becomes the drain, and a new outlet 4 in (10 cm) above the floor leaves the mud below it. ' + _L('#tinaco', 'Job 3, step by step'):
 '<b>El tinaco.</b> Cuando el arroyo da menos de lo que gasta la casa, la única salida es el agua guardada. El hoyo roto pasa a ser el desagüe, y una salida nueva a 4 pulgadas (10 cm) del fondo deja el lodo abajo. ' + _L('#tinaco', 'Trabajo 3, paso a paso'),
'<b>Valves and the pipe to the filters.</b> Three valves set the tank beside the line, and 1 in pipe replaces the garden hose. The water goes off only for the final tie-in. ' + _L('#valves', 'Job 4, step by step'):
 '<b>Las llaves y el tubo a los filtros.</b> Tres llaves ponen el tinaco al lado de la línea, y un tubo de 1 pulgada sustituye la manguera de jardín. El agua se corta solo para el empate final. ' + _L('#valves', 'Trabajo 4, paso a paso'),
'<b>Test and handover.</b> The sediment cartridges go in, the first numbers go in the log, and everyone at the house switches the valves once. The gauge follows once it is bought. ' + _L('#test', 'Job 5, step by step'):
 '<b>Prueba y entrega.</b> Se ponen los cartuchos de sedimento, los primeros números se apuntan en la hoja, y cada persona de la casa cambia las llaves una vez. El manómetro va después, cuando se compre. ' + _L('#test', 'Trabajo 5, paso a paso'),
})

# Dec 5, 2026: the side stub closed with a small valve; a broken, taped valve found on the slope (Job 1, part 2,
# work.html#hillvalve); the pipe showing above ground on the slope
ES_NEW.update({
# Why change it
"<b>Pressure</b>Comes from height or from a pump. The stream sits 115 to 150 ft above the house, so the height is there. Leaks waste it: two are closed and one is left. A long thin pipe wastes it too.":
 "<b>Presión</b>Viene de la altura o de una bomba. El arroyo está de 115 a 150 pies más arriba que la casa, así que altura hay. Los botes de agua la desperdician: ya se cerraron dos y queda uno. Un tubo largo y fino también la desperdicia.",
"Until Dec 4, a hole near the top of the line dumped water on the ground, and until Dec 5 an open side stub by the intake let water out. What remains: a broken, taped valve on the slope still sprays, and the last 1,500 ft or so runs in pipe about 1 in wide, maybe 3/4 in at that valve.":
 "Hasta el 4 de dic., un hoyo cerca del comienzo de la línea botaba el agua al suelo, y hasta el 5 de dic. se botaba agua por un tubito abierto junto a la toma. Lo que queda: una llave rota en la ladera, forrada con cinta, sigue echando agua, y los últimos 1,500 pies, más o menos, van en un tubo de como 1 pulgada, puede que de 3/4 en esa llave.",
'Leak repair ' + DX('job:leak') + '<br>Side stub closed with a small valve <span class="chip p1">done Dec 5</span><br>A new valve in place of the broken one on the slope <span class="chip bad">next</span><br>Pressure reading, then bigger pipe or the pump <span class="chip p2">phase 2</span>':
 'Tapar el bote de agua ' + DX('job:leak') + '<br>Tubito cerrado con una llavecita <span class="chip p1">hecho el 5 de dic.</span><br>Una llave nueva en lugar de la rota de la ladera <span class="chip bad">lo próximo</span><br>Lectura de presión, y después tubo más gordo o la bomba <span class="chip p2">fase 2</span>',
# The system today
"3 in pipe stepping down to 2 in, then 1 1/2 in, with a shutoff valve, a capped cleanout and a small drain tap along the way. The open side stub at the stream crossing was closed with a small valve on Dec 5. The line was walked part by part on Dec 4 and 5; the list is further down.":
 "Tubo de 3 pulgadas que baja a 2 y después a pulgada y media, con una llave de paso, un registro con tapón y una llavecita de desagüe en el camino. El tubito abierto del cruce del arroyo se cerró con una llavecita el 5 de dic. La línea se recorrió parte por parte el 4 y el 5 de dic.; la lista está más abajo.",
'Nine more photos from the line and the house': 'Nueve fotos más de la línea y de la casa',
'Side stub <span class="chip p1">closed Dec 5</span>': 'Tubito del lado <span class="chip p1">cerrado el 5 de dic.</span>',
"Where the pipe crosses the stream bed, a short side branch let water out until Dec 5. Now a reducer, a short thin pipe and a small glue-on ball valve close it, strapped to the main pipe with zip ties. The valve opens and closes fine and stays closed. It can also let air out of the top of the line after work.":
 "Donde el tubo cruza el arroyo, por un ramalito a un lado se botaba agua hasta el 5 de dic. Ahora lo cierran una reducción, un tubito y una llavecita de bola de las de pegar, amarrados al tubo principal con tie wraps. La llavecita abre y cierra bien, y se queda cerrada. También sirve para sacarle el aire a la parte de arriba de la línea después de un trabajo.",
'Broken valve on the slope <span class="chip bad">replace next</span>': 'Llave rota en la ladera <span class="chip bad">lo próximo: cambiarla</span>',
"An older ball valve on the main line, out on the open slope about 435 ft (133 m) from the porch. It is wrapped in black tape from an earlier repair and still sprays from the middle of its body, and the wide muddy patch around it shows it has leaked for a long time. With the taps closed, the water there pushes at about 30 to 45 psi, more than tape can hold. A new valve goes in next. " + _L('#hillvalve', 'The steps'):
 "Una llave de bola vieja en la línea principal, en la ladera abierta, a unos 435 pies (133 m) de la galería. Está forrada con cinta negra de un arreglo de antes y sigue echando un chorro por el medio del cuerpo, y el lodazal ancho que tiene alrededor dice que lleva mucho tiempo botando agua. Con las plumas cerradas, el agua ahí empuja con unas 30 a 45 libras, más de lo que aguanta una cinta. Lo próximo es ponerle una llave nueva. " + _L('#hillvalve', 'Los pasos'),
'Pipe showing on the slope <span class="chip ok">watch it</span>': 'Tubo a la vista en la ladera <span class="chip ok">echarle un ojo</span>',
"Coming over the hill the pipe is mostly buried, but it pokes out in a few spots along the path, all within about 140 ft (42 m) of the broken valve. Feet, hooves and machetes reach it there.":
 "Bajando la loma el tubo va casi todo enterrado, pero se asoma en algunos sitios del camino, todos a menos de unos 140 pies (42 m) de la llave rota. Ahí lo alcanzan los pies, las patas de los animales y los machetes.",
'Side stub': 'Tubito del lado',
'Dec 5, 2026. A small ball valve on the stub, closed, strapped to the main pipe with zip ties.':
 '5 de dic. de 2026. Una llavecita de bola en el tubito, cerrada, amarrada al tubo principal con tie wraps.',
'Broken valve on the slope': 'Llave rota en la ladera',
'Dec 5, 2026. Taped from an earlier repair and spraying from its body. The tape measure lies across the pipe.':
 '5 de dic. de 2026. Forrada con cinta de un arreglo de antes, y echando agua por el cuerpo. La cinta de medir está atravesada sobre el tubo.',
'Pipe showing on the slope': 'Tubo a la vista en la ladera',
'Dec 5, 2026. The pipe in a worn path, coming over the hill.': '5 de dic. de 2026. El tubo en un caminito pelado, bajando la loma.',
# The line from the stream down
'Walked with GPS tracks and photos on Dec 4 and 5. In order, from the pool to the house:':
 'Recorrida con GPS y fotos el 4 y el 5 de dic. En orden, del charco a la casa:',
'<b>Stream crossing and the side stub.</b> The stub let water out until Dec 5. Now it has a small ball valve, kept closed and strapped to the main pipe with zip ties. <span class="chip p1">closed Dec 5</span>':
 '<b>Cruce del arroyo y el tubito del lado.</b> Por el tubito se botaba agua hasta el 5 de dic. Ahora tiene una llavecita de bola, cerrada y amarrada al tubo principal con tie wraps. <span class="chip p1">cerrado el 5 de dic.</span>',
'<b>Out of the woods, onto the open slope.</b> The pipe is mostly buried, but shows in a few spots along the path.':
 '<b>Saliendo del monte, a la ladera abierta.</b> El tubo va casi todo enterrado, pero se asoma en algunos sitios del camino.',
'<b>Broken valve.</b> About 765 ft (233 m) below the leak repair, an older ball valve on the line is wrapped in tape and still sprays. The pipe there may be 3/4 in. <span class="chip bad">replace next</span>':
 '<b>Llave rota.</b> Unos 765 pies (233 m) más abajo del arreglo del bote, una llave de bola vieja de la línea está forrada con cinta y sigue echando agua. Puede que ahí el tubo sea de 3/4. <span class="chip bad">lo próximo: cambiarla</span>',
'<b>Tinaco.</b> About 350 ft (106 m) further on. Offline: its hoses are broken, so the water goes around it. A garden hose carries the water on from here.':
 '<b>Tinaco.</b> Unos 350 pies (106 m) más adelante. Fuera de servicio: sus mangueras están rotas, así que el agua le pasa por el lado. De aquí en adelante el agua sigue por una manguera de jardín.',
# The plan
'The leaks get sealed. A gravel intake goes in and the dam gets patched. The tinaco is repaired and connected on a bypass. A 20 µm and a 5 µm sediment cartridge go ahead of the carbon in the filters. ' + _L('#station', 'Filter station setup'):
 'Se tapan los botes de agua. Se arma la toma con gravilla y se remienda la represita. Se repara el tinaco y se conecta con un bypass. En los filtros, un cartucho de sedimento de 20 micras y uno de 5 micras van antes del de carbón. ' + _L('#station', 'Cómo quedan los filtros'),
# Buy list
'Still open: at the broken valve on the slope the pipe looks like 3/4 in. A tape wrapped around it settles it: about 3.3 in (8.4 cm) for 3/4 in, about 4.1 in (10.5 cm) for 1 in.':
 'Falta por saber: en la llave rota de la ladera el tubo parece de 3/4. Una cinta enrollada alrededor lo aclara: unas 3.3 pulgadas (8.4 cm) si es de 3/4, unas 4.1 pulgadas (10.5 cm) si es de 1 pulgada.',
# How it goes together
'<b>The leak.</b> ' + DX('job-lead:leak') + ' the damaged piece was cut out and a new one glued in with two couplings. Left: a photo and a dry-finger check of the joints. ' + _L('#leak', 'Job 1, step by step') + '<br>Part 2, next: the broken valve found on the slope on Dec 5 is cut out and a new one glued in. ' + _L('#hillvalve', 'Part 2, step by step'):
 '<b>El bote de agua.</b> ' + DX('job-lead:leak') + ' se cortó el pedazo dañado y se pegó uno nuevo con dos coplings. Falta: una foto y pasarle un dedo seco a las uniones. ' + _L('#leak', 'Trabajo 1, paso a paso') + '<br>Segunda parte, lo próximo: se corta la llave rota que apareció en la ladera el 5 de dic. y se pega una nueva. ' + _L('#hillvalve', 'La segunda parte, paso a paso'),
'<b>The intake.</b> A lidded bucket with 1/4 in holes, buried in the deepest spot of the pool and packed with washed gravel, keeps collecting water when the stream runs low. The dam gets patched. The open side stub was closed with a small valve on Dec 5. ' + _L('#intake', 'Job 2, step by step'):
 '<b>La toma.</b> Una cubeta con tapa y hoyos de 1/4, enterrada en la parte más honda del charco y llena de gravilla lavada, sigue recogiendo agua cuando el arroyo está bajito. Se remienda la represita. El tubito abierto se cerró con una llavecita el 5 de dic. ' + _L('#intake', 'Trabajo 2, paso a paso'),
})

# Dec 5, 2026, evening: the hero status line links to the new journal page.
ES_NEW.update({
DX('status') + ' ' + '<a href="https://cmiano1.github.io/Dominican-House/water/journal.html">The journal: each day, with photos</a>':
 DX('status') + ' ' + '<a href="https://cmiano1.github.io/Dominican-House/water/journal.html">El diario: cada día, con fotos</a>',
})
