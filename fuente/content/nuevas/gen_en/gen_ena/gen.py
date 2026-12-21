import json

SW = "Swan, M. (2016). Practical English Usage (4.ª ed.). Oxford University Press"
CGEL = "Huddleston, R. y Pullum, G. K. (2002). The Cambridge Grammar of the English Language. Cambridge University Press"
LG = "Biber, D. et al. (1999). Longman Grammar of Spoken and Written English. Longman"
ROACH = "Roach, P. (2009). English Phonetics and Phonology (4.ª ed.). Cambridge University Press"
LE = "Swan, M. y Smith, B. (eds.) (2001). Learner English (2.ª ed.), capítulo sobre hablantes de español y catalán. Cambridge University Press"
CM = "Celce-Murcia, M., Brinton, D. y Goodwin, J. (2010). Teaching Pronunciation (2.ª ed.). Cambridge University Press"
OCD = "Oxford Collocations Dictionary for Students of English (2.ª ed., 2009). Oxford University Press"
WELLS = "Wells, J. C. (2008). Longman Pronunciation Dictionary (3.ª ed.). Pearson Longman"

Q = []


def q(tema, fam, dif, fuente, sit, preg, opts, ans, expl, tipos, just, rec):
    n = len(Q) + 1
    Q.append({
        "id": f"ENA-{n:03d}",
        "id_situacion": f"ENA-s{n:03d}",
        "componente": "Idioma extranjero: Inglés",
        "tema": tema,
        "familia": fam,
        "situacion": sit,
        "pregunta": preg,
        "opciones": dict(zip("ABC", opts)),
        "respuesta_correcta": ans,
        "explicaciones_por_opcion": dict(zip("ABC", expl)),
        "tipo_por_opcion": dict(zip("ABC", tipos)),
        "justificacion": just,
        "recordatorio": rec,
        "dificultad": dif,
        "fuente": fuente,
        "v": True,
    })


# 1
q("Gramática en contexto: present perfect y past perfect", "ENA-perfect", 3, SW + "; " + CGEL,
  "En una institución educativa oficial de Sogamoso (Boyacá), la docente Marcela Rincón revisa los textos de 34 estudiantes de grado 10.° sobre sus vacaciones; la actividad vale el 15 % del periodo y se califica con una rúbrica de cuatro criterios. Valentina escribió: «I have visited Cartagena last December, and I have never seen the sea before that trip.» El mismo patrón aparece en once textos, así que la docente quiere una retroalimentación escrita que corrija las dos formas verbales y explique la razón de cada una.",
  "¿Cuál retroalimentación corrige las dos formas verbales de Valentina con la explicación acertada?",
  ("corregir a «I visited… I have never seen…»: solo la visita tiene una fecha terminada",
   "corregir a «I visited… I had never seen…»: hay un pasado fechado y algo anterior a él",
   "corregir a «I have visited… I had never seen…»: visitar es una experiencia de vida"),
  "B",
  ("Corrige bien la primera forma, pero «have never seen» abarca la vida hasta hoy; el sentido es «hasta antes de ese viaje», que pide past perfect.",
   "«Last December» es un tiempo terminado y pide past simple; la experiencia previa a ese punto del pasado se expresa con past perfect: «I had never seen».",
   "Con un adverbio de tiempo terminado como «last December», el present perfect no es posible en inglés estándar, aunque la visita sea una experiencia."),
  ("Corrección incompleta", "Correcta", "Regla aplicada fuera de contexto"),
  "**La regla.** El present perfect conecta el pasado con el presente y no admite adverbios de tiempo terminado (last December, in 2020, yesterday); con ellos se usa past simple. Para una situación anterior a otro punto del pasado se usa past perfect. **Interpretación.** El estudiante hispanohablante traslada el pretérito perfecto compuesto («he visitado») y no distingue el punto de referencia de la segunda acción. **En este caso.** «Last December» fija la visita en un pasado cerrado: «I visited». La segunda cláusula dice que nunca había visto el mar antes de ese viaje, es decir, hasta un punto del pasado: «I had never seen». **Las trampas.** Una opción corrige solo la primera forma y deja un present perfect que habla de toda la vida hasta hoy; la otra justifica el present perfect por ser «experiencia» e ignora el adverbio que lo bloquea.",
  "Con fecha terminada, past simple; antes de un punto del pasado, past perfect.")

# 2
q("Gramática en contexto: present perfect continuous", "ENA-perfect-cont", 3, SW + "; " + LG,
  "El docente Julián Erazo, de una institución educativa oficial de Pasto (Nariño), lleva un club de lectura con 29 estudiantes de grado 11.° que se reúne los jueves en la biblioteca. Cada estudiante diligencia un registro mensual en inglés. Samuel escribió: «This month I've been reading three novels from the school library, and now I've started a fourth one.» En la reunión, Samuel cuenta que ya terminó esas tres novelas. El club prestó 87 libros este semestre, y el docente quiere comentar la primera cláusula sin tocar la segunda.",
  "¿Qué comentario debe hacer el docente sobre la primera cláusula del registro de Samuel?",
  ("cambiar a «I've read», porque «read» es un verbo de estado que no admite la forma continua",
   "dejarla igual, porque «this month» es un periodo abierto que exige la forma continua",
   "cambiar a «I've read», porque al contar unidades terminadas se usa el perfecto simple"),
  "C",
  ("Llega a la misma corrección por una razón falsa: «read» es un verbo de acción y admite la forma continua («I've been reading all afternoon»).",
   "Un periodo abierto admite tanto el perfecto simple como el continuo; lo que decide aquí es que se cuentan libros terminados.",
   "Cuando se dice cuántas unidades se completaron (three novels) se usa el present perfect simple; el continuo enfoca la actividad o su duración."),
  ("Misma conclusión, razón errada", "Regla aplicada fuera de contexto", "Correcta"),
  "**La regla.** El present perfect continuous enfatiza la actividad en curso o su duración («I've been reading for two hours»); el present perfect simple presenta resultados completos y es el que se usa al indicar cuántas veces o cuántas unidades («I've read three novels»). **Interpretación.** No es un asunto del periodo de tiempo, porque ambos aspectos aceptan «this month»; tampoco del tipo de verbo, porque «read» es dinámico. **En este caso.** Samuel cuenta tres novelas que ya terminó, de modo que la forma esperada es «I've read three novels». La segunda cláusula ya es correcta. El dato de los 87 libros prestados no influye. **Las trampas.** Una opción acierta la corrección con una regla falsa sobre verbos de estado; la otra atribuye al periodo abierto una exigencia que no existe.",
  "Si cuentas cuántos terminaste, perfecto simple; si hablas de la actividad, continuo.")

# 3
q("Gramática en contexto: past perfect en la narración", "ENA-narrativa", 3, SW + "; " + CGEL,
  "En una institución educativa oficial de Montería (Córdoba), la docente Yuranis Petro prepara a 38 estudiantes de grado 9.° para un concurso municipal de cuentos cortos en inglés, que exige textos de máximo 250 palabras. Al revisar el borrador de Kevin encuentra: «When we got to the bus station, the last bus left, so we slept at my aunt's house.» Kevin le explica que perdieron el bus porque llegaron tarde. La docente quiere conservar ese sentido con el menor cambio posible.",
  "Para que la oración exprese con claridad que perdieron el último bus, la segunda cláusula debe quedar así…",
  ("the last bus had left", "the last bus was leaving", "the last bus has left"),
  "A",
  ("El past perfect ubica la salida del bus antes de la llegada; así queda claro que ya no estaba y que tuvieron que dormir donde la tía.",
   "El past continuous indica que el bus estaba saliendo en ese momento: aún podían alcanzarlo, y eso no encaja con «so we slept at my aunt's house».",
   "El present perfect conecta con el presente y no cabe en una narración en pasado introducida por «When we got…»."),
  ("Correcta", "Aspecto equivocado", "Tiempo fuera del marco narrativo"),
  "**La regla.** En una narración en pasado, el past perfect marca una acción anterior a otro punto del pasado; con «when» + past simple en ambas cláusulas se entiende que las acciones son sucesivas o casi simultáneas. **Interpretación.** «When we got there, the last bus left» sugiere que el bus salió justo al llegar ellos, lo que deja ambiguo si lo perdieron por llegar tarde. **En este caso.** Kevin aclara que llegaron tarde: la salida ocurrió antes, así que «the last bus had left» expresa la causa de dormir en casa de la tía. El límite de 250 palabras y el concurso son datos de relleno. **Las trampas.** El past continuous describe una salida en curso, compatible con alcanzar el bus; el present perfect rompe el marco temporal de la narración.",
  "Lo que ya había pasado cuando llegaste va en past perfect.")

# 4
q("Gramática en contexto: formas de futuro", "ENA-futuro", 3, SW + "; " + LG,
  "El docente Wilmer Epiayú, de una institución educativa oficial de Riohacha (La Guajira), pide a 31 estudiantes de grado 8.° escribir un correo a un amigo sobre sus planes del fin de semana. Daniela escribió: «Next Saturday I will visit my grandmother in Maicao. I already bought the bus tickets, and she knows I'm coming.» El docente nota que la mitad del curso usa «will» para todo futuro y quiere aprovechar el caso; la sesión siguiente es de 55 minutos.",
  "El docente quiere presentar la forma más natural para ese contexto y la razón que la sustenta. ¿Cuál explicación es la acertada?",
  ("usar «I visit», porque una acción futura con fecha fija se expresa en presente simple",
   "usar «I'm visiting», porque es un plan personal ya acordado, con boletos comprados",
   "usar «I will visit», porque la decisión se toma en el momento de escribir el correo"),
  "B",
  ("El presente simple con valor de futuro se reserva para horarios y calendarios oficiales (the bus leaves at 6), no para planes personales.",
   "El presente continuo es la forma natural para arreglos personales ya hechos; los boletos comprados y la abuela avisada lo confirman.",
   "«Will» para decisiones espontáneas no encaja: el correo dice que los boletos ya se compraron, es decir, que el plan estaba decidido."),
  ("Regla aplicada fuera de contexto", "Correcta", "Razón contradicha por el caso"),
  "**La regla.** El inglés usa el presente continuo para arreglos personales ya fijados («I'm meeting Ana tomorrow»), «be going to» para intenciones, «will» para decisiones tomadas al hablar, predicciones y promesas, y el presente simple para horarios. **Interpretación.** «Will» no es agramatical aquí, pero no es la forma más natural: el texto aporta evidencia de un arreglo ya hecho. **En este caso.** Daniela ya compró los boletos y la abuela la espera; eso es un arreglo, de modo que «I'm visiting my grandmother» es la opción más ajustada («I'm going to visit» también sería natural, pero no figura entre las opciones). La duración de la sesión no cambia el análisis. **Las trampas.** El presente simple se confunde con el de horarios; «will» se justifica con una decisión espontánea que el propio texto contradice.",
  "Plan con boletos y cita: presente continuo; horario oficial: presente simple.")

# 5
q("Gramática en contexto: going to para predicción", "ENA-futuro", 2, SW,
  "En una institución educativa oficial de Leticia (Amazonas), la docente Sandra Ahué trabaja el clima con 27 estudiantes de grado 7.° usando fotos del río y del cielo tomadas por ellos mismos. Muestra una foto de nubes negras sobre el río y escribe: «Look at those clouds! It's going to rain.» Una estudiante, Camila, pregunta por qué el libro no dice «It will rain», si en la unidad anterior aprendieron que «will» sirve para predicciones. La clase usa un libro de texto de 2018.",
  "¿Cuál explicación debe dar la docente a la pregunta de Camila sobre «going to» y «will»?",
  ("la forma «will» solo se usa con sujetos personales y nunca con fenómenos del tiempo",
   "la forma «going to» señala una lluvia más lejana en el tiempo que la que expresa «will»",
   "la forma «going to» marca una predicción basada en una evidencia presente: las nubes"),
  "C",
  ("Falso: «It will rain tomorrow, according to the forecast» es correcto; «will» no depende de que el sujeto sea una persona.",
   "La distancia temporal no distingue las formas; «going to» con evidencia suele indicar algo inminente, no algo lejano.",
   "Ambas expresan predicción, pero «going to» se prefiere cuando una evidencia presente anuncia el hecho, como las nubes negras."),
  ("Regla inventada", "Contraste invertido", "Correcta"),
  "**La regla.** «Will» y «be going to» expresan predicciones. «Be going to» se prefiere cuando la predicción se apoya en una evidencia presente («Look at those clouds!»); «will» es habitual para predicciones basadas en opinión, conocimiento o información general. **Interpretación.** La duda de Camila es razonable: lo aprendido sobre «will» no es falso, pero le falta el matiz de la evidencia. **En este caso.** La exclamación «Look at those clouds!» introduce la evidencia visible, por eso el libro usa «It's going to rain». El año del libro y el origen de las fotos no deciden nada. **Las trampas.** Una opción inventa una restricción de sujeto para «will»; la otra invierte la relación temporal, pues «going to» con evidencia suele anunciar algo inminente.",
  "Si lo estás viendo venir, «going to».")

# 6
q("Gramática en contexto: primer y segundo condicional", "ENA-condicional", 3, SW + "; " + CGEL,
  "En una institución educativa oficial de Yopal (Casanare), el docente Hernán Cachay acompaña a 24 estudiantes de grado 10.° que presentan proyectos en la feria departamental de ciencia. Brayan, uno de los cinco finalistas, escribió en su bitácora: «If I win the science fair, I would buy a microscope for the school.» En la tutoría, Brayan explica que su proyecto quedó primero en la ronda local y que cree que tiene muy buenas opciones. La feria se hace dentro de dos semanas en el coliseo.",
  "Dado lo que Brayan explicó sobre sus opciones, ¿cuál corrección respeta su intención comunicativa?",
  ("If I win the science fair, I will buy a microscope for the school",
   "If I won the science fair, I would buy a microscope for the school",
   "If I will win the science fair, I will buy a microscope for the school"),
  "A",
  ("Primer condicional: condición real y probable (presente simple) con resultado futuro (will). Coincide con lo que Brayan cree de sus opciones.",
   "Es gramatical, pero el segundo condicional presenta la victoria como hipotética o poco probable, lo contrario de lo que Brayan expresó.",
   "En la cláusula con «if» que expresa una condición no se usa «will»: el futuro se marca solo en la cláusula principal."),
  ("Correcta", "Forma correcta, sentido cambiado", "Sobrecorrección"),
  "**La regla.** El primer condicional (if + presente simple, will + infinitivo) expresa condiciones reales o probables; el segundo (if + pasado, would + infinitivo) expresa condiciones hipotéticas, improbables o contrarias a la realidad presente. En la cláusula condicional no se usa «will» con valor de futuro. **Interpretación.** El error de Brayan mezcla los dos tipos; hay dos correcciones gramaticales posibles, y la elección depende de lo que el estudiante quiere decir. **En este caso.** Brayan es finalista, ganó la ronda local y cree tener buenas opciones: la condición es real, así que el primer condicional es el adecuado. La fecha y el lugar de la feria son relleno. **Las trampas.** El segundo condicional es correcto en forma, pero cambia el sentido; poner «will» en ambas cláusulas viola la regla de la cláusula con «if».",
  "Si es probable, if + presente y will; si es hipotético, if + pasado y would.")

# 7
q("Gramática en contexto: condicional mixto", "ENA-mixto", 3, SW + "; " + CGEL,
  "En una institución educativa oficial de Duitama (Boyacá), la docente Liliana Pulido recibe de un colega una guía de condicionales para 33 estudiantes de grado 11.°, lista para imprimir en 40 copias. Uno de los ejercicios dice: «Find and correct the mistake: If I had studied medicine, I would be a doctor now.» La clave del colega indica que la respuesta es «I would have been a doctor now», con la nota «third conditional». La docente debe decidir antes de fotocopiar la guía.",
  "¿Qué decisión debe tomar la docente sobre ese ítem de la guía antes de fotocopiarla para el grupo?",
  ("aceptar la clave, porque una condición pasada exige siempre «would have» + participio",
   "rechazarla: es un condicional mixto, condición pasada con resultado en el presente",
   "rechazarla, porque «had studied» debe pasar a «studied» para concordar con «would be»"),
  "B",
  ("El tercer condicional pide «would have» solo cuando el resultado también es pasado; aquí «now» sitúa el resultado en el presente.",
   "La oración es correcta: el condicional mixto combina «if» + past perfect con «would» + infinitivo para un resultado presente; «now» lo confirma.",
   "Rechaza la clave, pero propone otro cambio errado: «If I studied medicine» hablaría de una condición presente hipotética, no de una decisión pasada."),
  ("Regla general donde rige la excepción", "Correcta", "Misma conclusión, razón errada"),
  "**La regla.** El tercer condicional (if + past perfect, would have + participio) une condición y resultado pasados. El condicional mixto más frecuente une una condición pasada irreal (if + past perfect) con un resultado presente (would + infinitivo): «If I had studied medicine, I would be a doctor now». **Interpretación.** Una guía que obliga a «would have been» junto a «now» produce una oración anómala y enseña una regla rígida que el inglés no tiene. **En este caso.** La oración original no tiene error; el ítem debe reformularse o eliminarse. El número de copias es un dato de relleno. **Las trampas.** Una opción aplica el tercer condicional como regla única; la otra rechaza la clave, pero propone convertir la condición en presente, lo que cambia el sentido.",
  "Condición pasada con efecto hoy: had + participio y would + verbo.")

# 8
q("Gramática en contexto: condicional mixto con resultado pasado", "ENA-mixto", 3, SW + "; " + CGEL,
  "La docente Diana Cubillos, de una institución educativa oficial de Chía (Cundinamarca), prepara un quiz de extensión de nivel B2 para los 12 estudiantes de grado 11.° con mejor desempeño, que aspiran a una beca municipal. Escribe el contexto: «Laura is a very shy person. Yesterday the principal asked for a volunteer to speak at the assembly, but Laura stayed silent.» Luego plantea el ítem: «If Laura weren't so shy, she ___ at the assembly yesterday.» El quiz tiene 15 ítems y dura 30 minutos.",
  "¿Cuál forma completa el ítem de manera correcta y coherente con el contexto que escribió la docente?",
  ("would speak", "would have spoke", "would have spoken"),
  "C",
  ("«Would speak» expresaría un resultado presente o habitual; «yesterday» exige un resultado pasado irreal.",
   "La estructura es la adecuada, pero «spoke» es el pasado simple; después de «have» va el participio «spoken».",
   "Condicional mixto: condición presente y permanente (weren't so shy) con resultado pasado irreal (would have + participio), como pide «yesterday»."),
  ("Resultado en el tiempo equivocado", "Participio mal formado", "Correcta"),
  "**La regla.** Hay un segundo tipo de condicional mixto: condición presente o permanente irreal (if + past simple, con «were» posible para todas las personas) y resultado pasado irreal (would have + participio): «If Laura weren't so shy, she would have spoken». **Interpretación.** El ítem combina dos decisiones: el tiempo del resultado y la forma del participio de un verbo irregular. **En este caso.** La timidez es un rasgo permanente de Laura, por eso va en presente irreal; el hecho de no hablar ocurrió ayer, por eso el resultado va en pasado irreal: «would have spoken». La beca y el tiempo del quiz son relleno. **Las trampas.** «Would speak» ignora «yesterday»; «would have spoke» acierta la estructura, pero usa el pasado simple en lugar del participio, error frecuente con verbos irregulares.",
  "Rasgo permanente + hecho pasado: if + pasado, would have + participio.")

# 9
q("Gramática en contexto: voz pasiva", "ENA-pasiva", 2, SW,
  "El docente Jhon Freddy Mosquera, de una institución educativa oficial de Quibdó (Chocó), revisa con 30 estudiantes de grado 9.° unos reportes sobre lugares del barrio. Yeisón escribió: «The new library was build in 2019, and it is visit by many students every day.» El docente ya explicó la voz pasiva hace dos semanas con ejemplos sobre el río Atrato y quiere que la corrección deje explícita la estructura completa de la pasiva.",
  "¿Cuál corrección deja explícita la estructura correcta de la voz pasiva en el reporte de Yeisón?",
  ("escribir «was built» e «is visited»: la pasiva es «be» conjugado más el participio pasado",
   "escribir «was builded» e «is visited»: el participio regular se forma siempre con -ed",
   "escribir «built» y «visits»: sin «be», el sujeto ya indica que recibe la acción"),
  "A",
  ("La pasiva se forma con «be» en el tiempo requerido más el participio: «was built» (build es irregular) e «is visited».",
   "«Build» es irregular (build–built–built); aplicar -ed a todo verbo es una sobregeneralización típica del aprendiz.",
   "Sin «be» no hay pasiva: «The library built in 2019…» y «it visits» cambian el sentido o dejan la oración incompleta."),
  ("Correcta", "Sobregeneralización", "Omisión del auxiliar"),
  "**La regla.** La voz pasiva se construye con el verbo «be» conjugado en el tiempo correspondiente y el participio pasado del verbo principal: «was built», «is visited». **Interpretación.** El estudiante sí marcó el auxiliar «be», pero dejó el verbo principal en forma base, un error frecuente cuando el participio irregular no se ha fijado. **En este caso.** «Build» es irregular y su participio es «built»; «visit» es regular y su participio es «visited». La referencia al río Atrato y el tiempo transcurrido son relleno. **Las trampas.** Una opción regulariza «build» con -ed; la otra elimina el auxiliar y convierte la oración en activa o incompleta.",
  "Pasiva: be conjugado + participio, también con verbos irregulares.")

# 10
q("Gramática en contexto: causativa have something done", "ENA-causativa", 3, SW + "; " + LE,
  "En una institución educativa oficial de Girardot (Cundinamarca), la docente Paola Sabogal pide a 28 estudiantes de grado 10.° un diario de la semana. Mateo escribió: «Yesterday I cut my hair at the barber's next to the park.» Al leerlo en voz alta, varios compañeros se rieron e imaginaron a Mateo cortándose el pelo solo frente al espejo de la barbería. Mateo aclara que fue el barbero quien lo hizo. El diario se lleva en un cuaderno cuadriculado.",
  "¿Cuál versión expresa con claridad que fue otra persona quien le hizo el corte a Mateo?",
  ("Yesterday I cut myself the hair at the barber's",
   "Yesterday I had my hair cut at the barber's",
   "Yesterday I made cut my hair at the barber's"),
  "B",
  ("Calca «me corté el pelo»: «cut myself» significa herirse, y el inglés usa el posesivo, no el artículo, con las partes del cuerpo.",
   "La estructura causativa «have + objeto + participio» indica que otra persona realiza el servicio: «I had my hair cut».",
   "Calca «me hice cortar»: el «make» causativo va con objeto + infinitivo sin «to» (made him wait) y aquí rompe ese orden."),
  ("Calco del español", "Correcta", "Estructura causativa equivocada"),
  "**La regla.** Para servicios que otra persona realiza se usa la estructura causativa «have/get + objeto + participio pasado»: «I had my hair cut», «We got the roof repaired». **Interpretación.** En español, «me corté el pelo» suele entenderse como servicio; en inglés, «I cut my hair» indica que la persona lo hizo ella misma. **En este caso.** Mateo aclara que lo hizo el barbero, así que la forma adecuada es «I had my hair cut at the barber's». El tipo de cuaderno es relleno. **Las trampas.** Las dos opciones restantes son calcos del español: una traslada el reflexivo y el artículo («myself the hair»); la otra traslada la perífrasis «hacerse cortar» con «make», que en inglés significa obligar a alguien a hacer algo.",
  "Servicio que te hacen: have + objeto + participio.")

# 11
q("Gramática en contexto: reported speech", "ENA-reported", 3, SW + "; " + CGEL,
  "El docente practicante Andrés Galvis, en una institución educativa oficial de Barrancabermeja (Santander), elaboró una guía de estilo indirecto para 35 estudiantes de grado 10.°. En un ítem, el texto dice: «The science teacher said, \"Water boils at 100 °C at sea level.\"» La clave acepta solo «The science teacher said that water boiled at 100 °C at sea level» y marca como error «…said that water boils…». Su tutora, la docente Gloria Ardila, revisa la guía antes del miércoles.",
  "¿Qué ajuste debe pedir la tutora a la clave de ese ítem antes de que la guía llegue a los estudiantes?",
  ("mantenerla, porque tras un verbo introductor en pasado el cambio de tiempo es obligatorio",
   "cambiar la clave a «had boiled», porque el hecho ocurrió antes del momento del reporte",
   "aceptar «boils» y «boiled», porque el cambio es opcional si el hecho sigue siendo cierto"),
  "C",
  ("El retroceso de tiempo no es obligatorio cuando lo reportado sigue siendo verdadero al momento de reportarlo, como una ley física.",
   "«Had boiled» indicaría algo anterior y terminado; una verdad general no retrocede dos tiempos.",
   "Con verdades generales o situaciones vigentes, el inglés admite conservar el presente o retroceder; ambas respuestas deben aceptarse."),
  ("Regla general donde rige la excepción", "Retroceso doble", "Correcta"),
  "**La regla.** En el estilo indirecto, después de un verbo introductor en pasado, el tiempo suele retroceder (is → was). Sin embargo, si lo dicho sigue siendo cierto al momento de reportarlo, el retroceso es opcional: «She said that water boils / boiled at 100 °C». **Interpretación.** Una clave que acepta solo una forma enseña como obligatoria una regla que el uso real no exige y penaliza una respuesta correcta. **En este caso.** El punto de ebullición del agua a nivel del mar es una verdad general; ambas formas son válidas y la guía debe aceptarlas. El día de revisión es relleno. **Las trampas.** Una opción aplica la regla general sin su excepción; la otra retrocede dos tiempos, como si se tratara de un hecho anterior y concluido.",
  "Si sigue siendo verdad, puedes no retroceder el tiempo.")

# 12
q("Gramática en contexto: preguntas indirectas", "ENA-reported-preg", 2, SW,
  "En una institución educativa oficial de Florencia (Caquetá), el docente Óscar Ninco trabaja con 32 estudiantes de grado 9.° un proyecto sobre la salud en la comunidad. Tras una visita al centro de salud, Luisa escribió en su informe: «The nurse asked me where did I live and if I had any allergies.» El docente nota que la segunda parte está bien construida y decide usar la primera como ejemplo en el tablero; el informe completo tiene 180 palabras.",
  "¿Cuál versión corrige la oración de Luisa con el orden propio de la pregunta indirecta?",
  ("The nurse asked me where I lived and if I had any allergies",
   "The nurse asked me where did I lived and if I had any allergies",
   "The nurse asked me where I did live and if I had any allergies"),
  "A",
  ("En la pregunta indirecta va el orden de oración afirmativa (sujeto + verbo), sin «do» y con el tiempo retrocedido: «where I lived».",
   "Mantiene la inversión de la pregunta directa y además marca el pasado dos veces: «did… lived» es agramatical.",
   "Conserva un «did» innecesario; en la pregunta indirecta neutra no se usa el auxiliar «do», y «I did live» suena enfático."),
  ("Correcta", "Auxiliar duplicado", "Auxiliar enfático fuera de lugar"),
  "**La regla.** Las preguntas indirectas o reportadas no invierten sujeto y auxiliar ni usan «do/does/did»: llevan el orden de la oración afirmativa. «Where do you live?» pasa a «She asked me where I lived». Las preguntas de sí o no se introducen con «if» o «whether». **Interpretación.** La estudiante transfiere el orden de la pregunta directa, un error muy frecuente entre aprendices. **En este caso.** La forma correcta es «where I lived»; la segunda parte («if I had any allergies») ya estaba bien. La extensión del informe es relleno. **Las trampas.** Una opción conserva la inversión y duplica el pasado; la otra elimina la inversión, pero deja un «did» que solo cabría con valor enfático.",
  "En la pregunta indirecta, orden de afirmación y sin do.")

# 13
q("Gramática en contexto: modales de deducción en pasado", "ENA-modales-ded", 3, SW + "; " + CGEL,
  "La docente Katherine Palencia, de una institución educativa oficial de Sincelejo (Sucre), trabaja modales con 36 estudiantes de grado 11.°. Presenta este diálogo: «A: Andrés isn't answering his phone, and his bag is still here. B: He ___ his phone in the classroom this morning; he always forgets it.» Varios estudiantes completan con «must had left», y la docente quiere explicar la forma correcta junto con su razón. La clase dura 50 minutos.",
  "¿Cuál explicación debe dar la docente para completar el diálogo de manera correcta?",
  ("usar «must had left», porque la deducción se refiere al pasado y pide el auxiliar «had»",
   "usar «must have left», porque deducir sobre el pasado pide modal + have + participio",
   "usar «had to leave», porque es el pasado de «must» en cualquiera de sus sentidos"),
  "B",
  ("Después de un modal va siempre la forma base: «have», nunca «had». El pasado lo marca el perfecto, no el modal.",
   "Para una conclusión lógica y segura sobre el pasado se usa «must have» + participio: «He must have left his phone in the classroom».",
   "«Had to» es el pasado de «must» de obligación; para la deducción se usa «must have» + participio."),
  ("Pasado marcado en el lugar equivocado", "Correcta", "Obligación en lugar de deducción"),
  "**La regla.** Los modales de deducción se refieren al pasado con la estructura modal + have + participio: «must have left» (casi seguro), «might have left» (posible), «can't have left» (imposible). Después de un modal va siempre la forma base. **Interpretación.** «Must» tiene dos sentidos: obligación y deducción. El pasado de la obligación es «had to», pero el de la deducción es «must have» + participio. **En este caso.** B deduce, por el hábito de Andrés, que dejó el teléfono en el salón: «He must have left his phone». La duración de la clase es relleno. **Las trampas.** «Must had left» marca el pasado en el lugar equivocado; «had to leave» traslada el pasado de la obligación a un contexto de deducción y diría que Andrés estaba obligado a dejarlo.",
  "Deducción en pasado: must/might/can't + have + participio.")

# 14
q("Gramática en contexto: deducción negativa en pasado", "ENA-modales-ded", 3, SW + "; " + CGEL,
  "En una institución educativa oficial de Ipiales (Nariño), el docente Fabián Rosero revisa con 26 estudiantes de grado 11.° un texto sobre un día escolar. Natalia escribió: «Ms. Torres ___ the exams yesterday. She was in Bogotá at a training session all day, and she came back at midnight.» Natalia quiere expresar que está segura de que la profesora no calificó los exámenes ese día. La sesión hace parte de un refuerzo voluntario de los viernes.",
  "¿Cuál forma, con su razón, expresa la deducción segura que Natalia quiere comunicar en su texto?",
  ("usar «might have graded», porque la evidencia solo permite expresar una posibilidad",
   "usar «shouldn't have graded», porque indica que no lo hizo por estar ausente",
   "usar «can't have graded», porque la evidencia descarta que lo haya hecho"),
  "C",
  ("«Might have» expresa una posibilidad abierta; la ausencia de todo el día y el regreso a medianoche permiten una deducción segura.",
   "«Shouldn't have graded» critica algo que sí se hizo; no expresa que la acción no ocurrió.",
   "«Can't have» + participio expresa una deducción negativa segura: la evidencia muestra que era imposible que calificara ese día."),
  ("Grado de certeza equivocado", "Crítica en lugar de deducción", "Correcta"),
  "**La regla.** Para deducciones sobre el pasado, «must have» expresa certeza afirmativa, «can't/couldn't have» certeza negativa y «might/may/could have» posibilidad. «Should/shouldn't have» no deduce: expresa crítica o arrepentimiento por algo que pasó o no pasó. **Interpretación.** La estudiante debe elegir el modal por el grado de certeza que aporta la evidencia y no por la traducción de «deber». **En este caso.** La profesora estuvo todo el día en Bogotá y volvió a medianoche: es imposible que haya calificado ese día, por eso «can't have graded». El carácter voluntario del refuerzo es relleno. **Las trampas.** Una opción baja la certeza a una mera posibilidad; la otra confunde deducción con crítica.",
  "Imposible en el pasado: can't have + participio.")

# 15
q("Gramática en contexto: mustn't y don't have to", "ENA-obligacion", 3, SW + "; " + LE,
  "El docente Edwin Lozano, de una institución educativa oficial de Tuluá (Valle del Cauca), redacta en inglés las instrucciones del examen final para 40 estudiantes de grado 9.°. Quiere decir que el diccionario está prohibido y que la calculadora no es necesaria, aunque quien la traiga puede usarla. Escribe: «Tomorrow's exam: You ___ bring a dictionary; dictionaries are not allowed. You ___ bring a calculator, but you can use one if you want.» El examen será a las 7:00 a. m. en el aula 12.",
  "¿Qué par de formas completa las instrucciones con el sentido que busca el docente?",
  ("mustn't … don't have to", "don't have to … mustn't", "mustn't … mustn't"),
  "A",
  ("«Mustn't» expresa prohibición (el diccionario no está permitido) y «don't have to», ausencia de obligación (la calculadora es opcional).",
   "Invierte los sentidos: prohibiría la calculadora, que sí se permite, y haría opcional el diccionario, que está prohibido.",
   "La segunda instrucción no prohíbe nada: dice que la calculadora puede usarse, por lo que «mustn't» contradice el resto de la oración."),
  ("Correcta", "Sentidos intercambiados", "Prohibición donde no la hay"),
  "**La regla.** En afirmativo, «must» y «have to» expresan obligación con matices cercanos; en negativo se separan: «mustn't» expresa prohibición y «don't have to», ausencia de obligación (no es necesario, pero se puede). **Interpretación.** El hispanohablante tiende a tratar «no tener que» y «no deber» como equivalentes, y el inglés exige distinguirlos. **En este caso.** El diccionario está prohibido: «You mustn't bring a dictionary». La calculadora es opcional: «You don't have to bring a calculator, but you can use one». La hora y el aula son relleno. **Las trampas.** Una opción intercambia los sentidos; la otra prohíbe ambas cosas, lo que choca con «but you can use one if you want».",
  "mustn't = prohibido; don't have to = no es necesario.")

# 16
q("Gramática en contexto: needn't have y didn't need to", "ENA-obligacion", 3, SW,
  "En una institución educativa oficial de Pamplona (Norte de Santander), la docente Mónica Jaimes atiende a 23 estudiantes de grado 11.° en una asesoría. Jerónimo cuenta que compró el cuadernillo de ejercicios por 45.000 pesos y que al día siguiente la institución entregó copias gratuitas a todos. Escribe: «I needn't have bought the workbook» y pregunta si es lo mismo que «I didn't need to buy the workbook». La docente quiere responder con precisión.",
  "¿Cuál explicación debe darle la docente a Jerónimo sobre la diferencia entre las dos oraciones?",
  ("son equivalentes: ambas dicen siempre que compró algo que luego resultó innecesario",
   "la forma «needn't have bought» dice que la compra se hizo y que resultó innecesaria",
   "la forma «needn't have bought» dice que no compró nada porque sabía que no hacía falta"),
  "B",
  ("«Didn't need to» informa que algo no era necesario y suele implicar que no se hizo; por sí solo no asegura que la acción ocurrió.",
   "«Needn't have» + participio señala una acción realizada que resultó innecesaria, justo lo que le pasó a Jerónimo.",
   "Invierte el sentido: «needn't have bought» implica que sí compró; para decir que no lo hizo se usa «I didn't need to buy it»."),
  ("Equivalencia falsa", "Correcta", "Sentido invertido"),
  "**La regla.** «Needn't have» + participio expresa que algo se hizo aunque no era necesario. «Didn't need to» + infinitivo expresa que algo no era necesario; por lo general implica que no se hizo, aunque el contexto puede indicar lo contrario. **Interpretación.** No son intercambiables: solo la primera asegura que la acción ocurrió. **En este caso.** Jerónimo compró el cuadernillo y luego le dieron una copia gratis, así que «I needn't have bought the workbook» describe con exactitud su situación. El precio es relleno. **Las trampas.** Una opción declara equivalentes las dos formas; la otra invierte el significado de «needn't have».",
  "needn't have + participio: lo hiciste y no hacía falta.")

# 17
q("Gramática en contexto: cláusulas relativas definitorias", "ENA-relativas", 3, SW + "; " + CGEL,
  "La docente Johana Forero, de una institución educativa oficial de Chiquinquirá (Boyacá), revisa descripciones familiares de 30 estudiantes de grado 8.°. Sara escribió: «I have three brothers. My brother, who lives in Tunja, is a nurse. The other two are still at school.» La docente nota que Sara usa comas en todas las cláusulas con «who» porque así lo vio en un ejemplo del libro. La descripción se expondrá en una cartelera del pasillo.",
  "¿Qué debe hacer la docente con la segunda oración de la descripción de Sara y por qué razón?",
  ("dejar las comas, porque toda cláusula con «who» que se refiere a personas va entre comas",
   "quitar las comas y cambiar «who» por «which», porque la cláusula define al hermano",
   "quitar las comas, porque, con tres hermanos, la cláusula identifica de cuál habla"),
  "C",
  ("Las comas no dependen del relativo sino de la función: entre comas, la cláusula añade información sobre algo ya identificado.",
   "Acierta en quitar las comas, pero «which» no se usa para personas; en la cláusula definitoria va «who» o «that».",
   "Con tres hermanos, «who lives in Tunja» identifica a cuál se refiere: es una cláusula definitoria y va sin comas."),
  ("Regla aplicada fuera de contexto", "Corrección con error añadido", "Correcta"),
  "**La regla.** Las cláusulas relativas definitorias identifican al referente y van sin comas («My brother who lives in Tunja» = el que vive en Tunja). Las explicativas o no definitorias añaden información sobre un referente ya identificado y van entre comas («My brother, who lives in Tunja,» da a entender que solo hay un hermano). **Interpretación.** La coma cambia el significado, no solo la puntuación. **En este caso.** Sara tiene tres hermanos; la cláusula sirve para distinguir al que vive en Tunja, así que debe ir sin comas. La cartelera es relleno. **Las trampas.** Una opción asocia las comas al pronombre «who»; la otra quita las comas, pero introduce «which», que no se usa para personas.",
  "Con comas: dato extra sobre alguien ya identificado; sin comas: dice cuál.")

# 18
q("Gramática en contexto: cláusulas relativas no definitorias", "ENA-relativas", 2, SW,
  "En una institución educativa oficial de Valledupar (Cesar), el docente Rafael Maestre revisa con 34 estudiantes de grado 10.° un folleto turístico en inglés hecho por un equipo. Una oración dice: «Bogotá, that is the capital of Colombia, has a cold climate.» El equipo también incluyó dos fotos de la plaza principal de Valledupar y un mapa de la región. El docente pide al equipo corregir el relativo sin cambiar la puntuación.",
  "¿Cuál corrección del pronombre relativo, con su razón, debe aceptar el docente en el folleto?",
  ("usar «which»: en las cláusulas explicativas, entre comas, no se usa «that»",
   "usar «where»: al hablar de una ciudad, el relativo debe ser siempre de lugar",
   "usar «who»: los nombres de ciudades capitales funcionan como nombres de persona"),
  "A",
  ("En una cláusula no definitoria se usa «which» para cosas o lugares y «who» para personas; «that» solo cabe en las definitorias.",
   "«Where» reemplaza una expresión de lugar (the city where I live); aquí el relativo es sujeto de «is», así que va «which».",
   "Las ciudades no se tratan como personas en inglés; «who» se reserva para personas y, a veces, para animales con nombre."),
  ("Correcta", "Relativo de lugar mal aplicado", "Regla inventada"),
  "**La regla.** En las cláusulas relativas no definitorias, separadas por comas, no se usa «that»: se usa «which» para cosas y lugares, y «who» para personas. «Where» sustituye a una expresión de lugar, no a un sujeto. **Interpretación.** El docente pidió conservar la puntuación, de modo que la cláusula sigue siendo explicativa: Bogotá ya está identificada y la cláusula solo añade información. **En este caso.** El relativo es sujeto de «is»: «Bogotá, which is the capital of Colombia, has a cold climate». Las fotos y el mapa son relleno. **Las trampas.** «Where» se elige solo porque Bogotá es un lugar, sin mirar la función del relativo; «who» inventa una regla para ciudades.",
  "Entre comas, nunca «that»: which para cosas, who para personas.")

# 19
q("Gramática en contexto: artículo genérico y to preposición", "ENA-articulos", 3, SW + "; " + LE,
  "El docente Luis Fernando Arrieta, de una institución educativa oficial de Lorica (Córdoba), asesora a 25 estudiantes de grado 11.° que escriben ensayos argumentativos para un foro municipal. María José inicia su ensayo con: «The education is the key to change our society.» El docente le explica que la oración tiene dos problemas distintos y quiere mostrarle una versión que corrija ambos. El foro se hará en la casa de la cultura.",
  "¿Cuál versión corrige los dos problemas de la oración inicial del ensayo de María José?",
  ("Education is the key to change our society",
   "Education is the key to changing our society",
   "The education is the key to changing our society"),
  "B",
  ("Corrige el artículo, pero deja «to change»: en «the key to», «to» es preposición y pide gerundio.",
   "Sin artículo, «education» se usa en sentido general; tras la preposición «to» de «the key to» va el gerundio «changing».",
   "Corrige el gerundio, pero mantiene «the» con un sustantivo abstracto en sentido general, calco de «la educación»."),
  ("Corrección incompleta", "Correcta", "Artículo genérico del español"),
  "**La regla.** En inglés, los sustantivos incontables o plurales usados en sentido general no llevan artículo («Education is important», «Dogs are loyal»), a diferencia del español. Además, en expresiones como «the key to», «be used to» o «look forward to», «to» es preposición y va seguida de sustantivo o gerundio. **Interpretación.** La oración combina dos interferencias: el artículo genérico del español y la lectura de todo «to» como marca de infinitivo. **En este caso.** La versión correcta es «Education is the key to changing our society». El lugar del foro es relleno. **Las trampas.** Cada distractor corrige solo uno de los dos problemas, por lo que ambos parecen razonables a primera vista.",
  "Sentido general: sin «the»; «the key to» + -ing.")

# 20
q("Gramática en contexto: artículo con profesiones", "ENA-articulos", 1, SW + "; " + LE,
  "En una institución educativa oficial de Garzón (Huila), la docente Ruth Perdomo trabaja la unidad de profesiones con 37 estudiantes de grado 6.°. Cada estudiante presenta a su familia con una foto. Juan Esteban escribe: «My mother is nurse and my father is engineer.» La docente nota que el error se repite en catorce presentaciones y decide hacer una corrección grupal al final de la clase, antes del descanso.",
  "¿Cuál versión corrige la oración de Juan Esteban sobre las profesiones de sus padres?",
  ("My mother is the nurse and my father is the engineer",
   "My mother is nurse and my father is an engineer",
   "My mother is a nurse and my father is an engineer"),
  "C",
  ("«The nurse» indicaría una enfermera concreta ya conocida (la del colegio, por ejemplo), no la profesión de la madre.",
   "Corrige solo la segunda parte; con un sustantivo contable singular que indica profesión también se necesita «a».",
   "Con profesiones en singular, el inglés exige el artículo indefinido: «a nurse», y «an» ante sonido vocálico: «an engineer»."),
  ("Artículo equivocado", "Corrección incompleta", "Correcta"),
  "**La regla.** Los sustantivos contables en singular necesitan determinante en inglés. Al decir la profesión de alguien se usa «a/an»: «She is a nurse», «He is an engineer»; «an» va ante sonido vocálico. **Interpretación.** En español se dice «es enfermera» sin artículo, y esa estructura se transfiere al inglés. **En este caso.** La oración correcta es «My mother is a nurse and my father is an engineer». El momento de la corrección es relleno. **Las trampas.** Una opción usa «the», que señala a una persona concreta y no la profesión; la otra corrige solo una de las dos profesiones.",
  "Profesión en singular: siempre a/an.")

# 21
q("Gramática en contexto: little, a little, few, a few", "ENA-cuantificadores", 3, SW,
  "El docente Camilo Rentería, de una institución educativa oficial de Honda (Tolima), acompaña a 22 estudiantes de grado 10.° en un proyecto de reciclaje. En el reporte semanal, el equipo de Laura escribió: «We have few time for the project, but we have a little ideas.» En la asesoría, Laura explica: «El tiempo no nos alcanza, pero sí tenemos algunas ideas buenas». El reporte se publica en el blog de la institución.",
  "¿Cuál versión corrige la oración del reporte y respeta lo que Laura quiso decir?",
  ("We have little time for the project, but we have a few ideas",
   "We have a few time for the project, but we have little ideas",
   "We have a little time for the project, but we have few ideas"),
  "A",
  ("«Little» va con incontables (time) e indica escasez; «a few» va con contables plurales (ideas) e indica una cantidad positiva.",
   "Mezcla los cuantificadores: «a few» no va con «time» (incontable) ni «little» con «ideas» (contable plural).",
   "Es gramatical, pero invierte el sentido: diría que hay algo de tiempo y casi ninguna idea, lo contrario de lo que explicó Laura."),
  ("Correcta", "Contable e incontable intercambiados", "Forma correcta, sentido invertido"),
  "**La regla.** «Little/a little» acompañan sustantivos incontables y «few/a few», contables en plural. Sin artículo («little», «few») el sentido es negativo (casi nada, insuficiente); con artículo («a little», «a few») el sentido es positivo (algo, unos cuantos). **Interpretación.** Hay dos decisiones: contable o incontable, y valor negativo o positivo. **En este caso.** Laura dice que el tiempo no alcanza (negativo, incontable: «little time») y que sí tienen algunas ideas (positivo, contable: «a few ideas»). El blog es relleno. **Las trampas.** Una opción mezcla cuantificadores y sustantivos; la otra respeta la gramática, pero invierte las valoraciones, error que solo se detecta si se lee la intención de Laura.",
  "Little/a little con incontables, few/a few con plurales; el «a» vuelve positivo.")

# 22
q("Gramática en contexto: sustantivos incontables", "ENA-cuantificadores", 2, SW + "; " + LE,
  "En una institución educativa oficial de Aguachica (Cesar), la docente Adriana Quintero revisa con 33 estudiantes de grado 11.° cartas formales de agradecimiento a la orientadora escolar. Andrés escribió: «The counselor gave us many advices and useful informations about university programs.» La docente ya corrigió la fecha y el saludo de la carta y ahora se ocupa de esta oración, que se repite con pequeñas variaciones en siete cartas.",
  "¿Cuál versión de la oración de la carta de Andrés es gramaticalmente correcta en inglés?",
  ("The counselor gave us many advice and useful information",
   "The counselor gave us a lot of advice and useful information",
   "The counselor gave us many pieces of advices and useful informations"),
  "B",
  ("Quita los plurales, pero «many» solo va con contables en plural; con «advice» se usa «a lot of», «much» o «some».",
   "«Advice» e «information» son incontables en inglés: no llevan -s y se cuantifican con «a lot of», «much» o «a piece of».",
   "«Pieces of» es una buena idea, pero el sustantivo sigue siendo incontable: «pieces of advice», nunca «advices»."),
  ("Cuantificador de contables", "Correcta", "Plural indebido"),
  "**La regla.** «Advice», «information», «furniture», «news» o «equipment» son incontables en inglés, aunque sus equivalentes en español sean contables («consejos», «informaciones»). No tienen plural y se cuantifican con «a lot of», «much», «some» o con unidades como «a piece of». **Interpretación.** El estudiante transfiere el plural del español y usa «many», reservado a contables. **En este caso.** La forma correcta es «a lot of advice and useful information». El arreglo de la fecha es relleno. **Las trampas.** Una opción corrige los plurales y deja «many»; la otra usa una unidad de medida válida, pero mantiene los plurales imposibles.",
  "Advice e information nunca llevan -s.")

# 23
q("Gramática en contexto: gerundio o infinitivo tras stop", "ENA-gerundio", 3, SW + "; " + CGEL,
  "La docente Claudia Mejía, de una institución educativa oficial de Puerto Asís (Putumayo), pide a 29 estudiantes de grado 9.° narrar su camino al colegio. Felipe escribió: «On the way to school, we stopped buying some bread at the bakery, and then we continued walking.» Felipe explica que se detuvieron en la panadería para comprar pan. La docente usa colores para marcar errores y quiere dejar una retroalimentación breve con la regla.",
  "¿Cuál retroalimentación debe escribir la docente junto a «stopped buying» en el texto de Felipe?",
  ("se mantiene «buying», porque después de «stop» siempre va un verbo terminado en -ing",
   "escribir «stopped for buy», porque la preposición «for» expresa el propósito de la parada",
   "escribir «stopped to buy», porque el infinitivo expresa el propósito de detenerse"),
  "C",
  ("«Stop + -ing» significa dejar de hacer algo; diría que dejaron de comprar pan, lo contrario de lo que pasó.",
   "Calca «para comprar»: después de «for» iría un gerundio o un sustantivo, y el propósito con verbo se expresa con «to + infinitivo».",
   "«Stop + to + infinitivo» significa detenerse para hacer algo: «we stopped to buy some bread»."),
  ("Regla incompleta", "Calco del español", "Correcta"),
  "**La regla.** Algunos verbos cambian de significado según los siga un gerundio o un infinitivo. «Stop + -ing» significa dejar de hacer algo («He stopped smoking»); «stop + to + infinitivo» significa detenerse para hacer otra cosa («We stopped to buy bread»). Algo parecido ocurre con «remember», «forget» o «try». **Interpretación.** No basta memorizar listas de verbos seguidos de -ing; hay que mirar el sentido. **En este caso.** Felipe se detuvo con el propósito de comprar, así que la forma es «we stopped to buy some bread». El uso de colores es relleno. **Las trampas.** Una opción aplica una lista memorizada sin atender al significado; la otra calca la preposición «para» del español.",
  "stop + -ing: dejar de; stop + to: parar para.")

# 24
q("Gramática en contexto: to como preposición", "ENA-gerundio-prep", 3, SW + "; " + LE,
  "En una institución educativa oficial de Fusagasugá (Cundinamarca), el docente Nelson Cifuentes prepara a 20 estudiantes de grado 11.° para una entrevista de intercambio con una familia anfitriona. Isabela escribió en su correo de presentación: «I'm looking forward to meet you, and I'm used to speak English with tourists at my parents' shop.» El correo tiene 140 palabras y se enviará el lunes. El docente quiere explicar las dos formas con una sola regla.",
  "¿Cuál explicación debe dar el docente sobre «to meet» y «to speak» en el correo de Isabela?",
  ("escribir «to meeting» y «to speaking»: en ambas expresiones «to» es preposición y pide -ing",
   "escribir «to meeting» y «to speak»: «be used to» va con infinitivo, igual que «used to»",
   "ambas quedan igual, porque «to» seguido de un verbo forma siempre el infinitivo"),
  "A",
  ("«Look forward to» y «be used to» terminan en la preposición «to», que va seguida de sustantivo o gerundio: «meeting», «speaking».",
   "Confunde «used to + infinitivo» (hábito pasado) con «be used to + -ing» (estar acostumbrado), que lleva gerundio.",
   "No todo «to» es partícula de infinitivo; en estas expresiones es preposición, y la preposición pide gerundio."),
  ("Correcta", "Confusión entre estructuras parecidas", "Regla general donde rige la excepción"),
  "**La regla.** Después de una preposición, el verbo va en gerundio. En expresiones como «look forward to», «be used to», «get used to» u «object to», «to» es preposición, no marca de infinitivo. En cambio, «used to + infinitivo» expresa un hábito pasado («I used to live in Neiva»). **Interpretación.** Una prueba útil es reemplazar el verbo por un sustantivo: «I'm looking forward to the trip» funciona, lo que muestra que «to» es preposición. **En este caso.** Isabela debe escribir «I'm looking forward to meeting you» y «I'm used to speaking English». La extensión del correo es relleno. **Las trampas.** Una opción mezcla «be used to» con «used to»; la otra aplica la regla general del infinitivo donde rige la excepción de la preposición.",
  "Si «to» admite un sustantivo después, es preposición: va -ing.")

# 25
q("Gramática en contexto: inversión tras adverbio negativo", "ENA-inversion", 3, SW + "; " + CGEL,
  "La docente Esther Zapata, de una institución educativa oficial de Caucasia (Antioquia), prepara con 15 estudiantes de grado 11.° un discurso en inglés para la clausura de la feria de ciencias, que tuvo 42 stands. Mariana quiere empezar con énfasis y escribe: «Never I have seen so many students at the science fair.» La docente quiere mantener «Never» al inicio de la oración y conservar el tiempo verbal que eligió Mariana.",
  "¿Cuál versión del discurso mantiene «Never» al inicio de la oración y es gramaticalmente correcta?",
  ("Never have I saw so many students at the science fair",
   "Never have I seen so many students at the science fair",
   "Never I had seen so many students at the science fair"),
  "B",
  ("Hace la inversión, pero usa el pasado simple «saw» en lugar del participio «seen», que es lo que pide «have».",
   "Con un adverbio negativo al inicio, el auxiliar va antes del sujeto: «Never have I seen»; el participio es «seen».",
   "Cambia el tiempo a past perfect sin necesidad y no invierte sujeto y auxiliar, como exige «Never» al inicio."),
  ("Participio mal formado", "Correcta", "Cambio de tiempo sin inversión"),
  "**La regla.** Cuando un adverbio o una expresión de sentido negativo o restrictivo (never, rarely, seldom, not only, hardly, little) se coloca al inicio de la oración para dar énfasis, se invierte el orden: auxiliar + sujeto + verbo. «Never have I seen…», «Rarely do we…». Es un rasgo de registro formal o retórico. **Interpretación.** Si se pide mantener «Never» al inicio, la inversión es obligatoria; la alternativa sin inversión sería «I have never seen…». **En este caso.** Con present perfect, el auxiliar es «have»: «Never have I seen so many students». El número de stands es relleno. **Las trampas.** Una opción invierte bien, pero usa el pasado simple en lugar del participio; la otra no invierte y además cambia el tiempo.",
  "Negativo al inicio: auxiliar antes del sujeto.")

# 26
q("Gramática en contexto: inversión con not only", "ENA-inversion", 3, SW + "; " + CGEL,
  "En una institución educativa oficial de Mompox (Bolívar), el docente Ricardo Mier dirige un taller de escritura con 18 estudiantes de grado 10.° que preparan perfiles de artistas locales para la emisora escolar. Ana Sofía escribió: «Not only she sings in the choir, but she also plays the guitar.» El docente quiere conservar la estructura enfática «Not only… but also» al inicio y que la oración sea correcta. Cada perfil dura dos minutos al aire.",
  "¿Cuál versión del perfil conserva el énfasis de «Not only» al inicio y es gramaticalmente correcta?",
  ("Not only she sings in the choir, but she also plays the guitar",
   "Not only sings she in the choir, but she also plays the guitar",
   "Not only does she sing in the choir, but she also plays the guitar"),
  "C",
  ("Es la oración original: con «Not only» al inicio de la oración, el inglés estándar exige invertir el auxiliar y el sujeto.",
   "Invierte el verbo léxico, como en español; en inglés moderno solo se invierte un auxiliar, por eso se necesita «does».",
   "En presente simple no hay auxiliar visible, así que se introduce «does»: «Not only does she sing»; la segunda parte no se invierte."),
  ("Inversión omitida", "Inversión con verbo léxico", "Correcta"),
  "**La regla.** Con «Not only» al inicio de la oración, la primera cláusula invierte el auxiliar y el sujeto. Si el verbo está en presente o pasado simple, se usa «do/does/did» como auxiliar: «Not only does she sing…». La segunda parte («but she also plays») conserva el orden normal. **Interpretación.** El hispanohablante tiende a invertir el verbo léxico («canta ella»), lo que en inglés moderno no se permite. **En este caso.** La forma correcta es «Not only does she sing in the choir, but she also plays the guitar». La duración del perfil es relleno. **Las trampas.** Una opción conserva el orden sin inversión; la otra invierte el verbo léxico en lugar de usar el auxiliar.",
  "Not only + does/did + sujeto + verbo base.")

# 27
q("Vocabulario: colocaciones con make y do", "ENA-colocaciones", 2, OCD + "; " + SW,
  "La docente Yolanda Ibargüen, de una institución educativa oficial de Tumaco (Nariño), lee los diarios de aprendizaje de 31 estudiantes de grado 8.°. Jhonier escribió: «I did a lot of mistakes in my homework, but I made my best.» La docente decide trabajar en la siguiente clase una lista de colocaciones con «make» y «do» y quiere empezar corrigiendo esta oración. El diario se escribe cada viernes durante 10 minutos.",
  "¿Cuál versión de la oración de Jhonier usa las colocaciones correctas con «make» y «do»?",
  ("I made a lot of mistakes in my homework, but I did my best",
   "I made a lot of mistakes in my homework, but I made my best",
   "I did a lot of mistakes in my homework, but I did my best"),
  "A",
  ("En inglés se dice «make a mistake» y «do your best»; son colocaciones fijas que no se deducen del verbo «hacer».",
   "Corrige «make a mistake», pero «make my best» no es una colocación; con «best» se usa «do».",
   "Corrige «do my best», pero mantiene «do a mistake», que es un error; con «mistake» se usa «make»."),
  ("Correcta", "Corrección incompleta", "Corrección incompleta"),
  "**La regla.** «Make» y «do» se reparten las funciones del verbo «hacer» del español mediante colocaciones: «make a mistake, make a decision, make a noise, make progress» frente a «do homework, do your best, do someone a favour, do exercise». Hay tendencias (do para tareas y actividades; make para crear o producir), pero las colocaciones se aprenden en bloque. **Interpretación.** El estudiante elige el verbo al azar porque ambos traducen «hacer». **En este caso.** La oración correcta es «I made a lot of mistakes…, but I did my best». La frecuencia del diario es relleno. **Las trampas.** Cada distractor corrige una sola de las dos colocaciones.",
  "make a mistake; do your best.")

# 28
q("Vocabulario: colocaciones con adjetivos", "ENA-colocaciones", 3, OCD,
  "En una institución educativa oficial de Mocoa (Putumayo), el docente Germán Jojoa trabaja con 27 estudiantes de grado 10.° un reporte del clima para la emisora escolar. Valeria escribió: «There was very strong rain last night, and this morning the traffic on the main road was very heavy.» El docente quiere que el reporte suene natural y marca la oración para revisar las colocaciones; el reporte se graba con el celular del docente.",
  "¿Qué ajuste de colocaciones debe pedir el docente en la oración del reporte de Valeria?",
  ("cambiar ambas a «strong», porque es el adjetivo de intensidad más general en inglés",
   "cambiar solo «strong rain» por «heavy rain»; «heavy traffic» ya es una colocación",
   "cambiar «heavy traffic» por «strong traffic», para mantener el mismo adjetivo"),
  "B",
  ("«Strong» combina con «wind» o «coffee», pero no con «rain» ni con «traffic»; la colocación no se elige por intensidad general.",
   "En inglés la lluvia intensa es «heavy rain» y el tráfico denso es «heavy traffic»; solo la primera combinación está mal.",
   "Cambia la colocación que estaba bien y deja la que estaba mal; «strong traffic» no es una combinación natural."),
  ("Generalización de un adjetivo", "Correcta", "Corrección del elemento correcto"),
  "**La regla.** Las colocaciones son combinaciones de palabras que los hablantes prefieren por uso y no por lógica: «heavy rain», «heavy traffic», «strong wind», «strong coffee», «high temperature». Traducir el adjetivo del español («lluvia fuerte») produce combinaciones comprensibles, pero poco naturales. **Interpretación.** El docente debe distinguir qué combinación falla y cuál ya es correcta, sin uniformar por simetría. **En este caso.** «Very strong rain» debe pasar a «very heavy rain»; «heavy traffic» está bien. El celular es relleno. **Las trampas.** Una opción generaliza «strong» a todo; la otra corrige justo la colocación correcta en nombre de la coherencia.",
  "La lluvia y el tráfico son heavy; el viento y el café, strong.")

# 29
q("Vocabulario: verbos frasales con look", "ENA-phrasal", 3, SW + "; Cambridge Dictionary (entradas «look after», «look up», «look for»)",
  "La docente Patricia Lemus, de una institución educativa oficial de Arauca (Arauca), corrige con 30 estudiantes de grado 9.° correos informales. Kevin quiere decir que este fin de semana debe cuidar a sus hermanitos porque su mamá está enferma, y que necesita consultar unas palabras en el diccionario para su ensayo. Su borrador dice: «This weekend I have to ___ my little brothers. I also need to ___ some words in the dictionary for my essay.» El correo va dirigido a un amigo en Saravena.",
  "¿Qué par de verbos frasales completa el correo de Kevin con el sentido que él quiere darle?",
  ("look for … look after", "look up … look for", "look after … look up"),
  "C",
  ("«Look for» es buscar algo y «look after» es cuidar; las partículas quedan en el orden contrario al sentido.",
   "«Look up» no significa cuidar, y «look for» se usa para buscar algo perdido, no para consultar un diccionario.",
   "«Look after» significa cuidar (a los hermanos) y «look up» significa consultar una palabra en un diccionario o una fuente."),
  ("Partículas intercambiadas", "Partícula equivocada", "Correcta"),
  "**La regla.** En los verbos frasales, la partícula cambia el significado del verbo base: «look after» (cuidar), «look for» (buscar algo que se ha perdido o que se quiere encontrar), «look up» (consultar información en un diccionario, una lista o una fuente). **Interpretación.** El aprendiz suele traducir «buscar» siempre como «look for», aunque «buscar una palabra en el diccionario» es «look up a word». **En este caso.** Kevin cuidará a sus hermanos («look after my little brothers») y consultará palabras («look up some words»). El destinatario del correo es relleno. **Las trampas.** Un distractor invierte las partículas; el otro usa «look for» para el diccionario, calco directo de «buscar».",
  "look after = cuidar; look up = consultar; look for = buscar.")

# 30
q("Vocabulario: verbos frasales separables", "ENA-phrasal", 2, SW,
  "En una institución educativa oficial de San Andrés (San Andrés y Providencia), el docente Kenneth Archbold redacta con 19 estudiantes de grado 10.° las normas del laboratorio en inglés. Un estudiante propone: «Please turn off it before you leave the lab», refiriéndose al mechero. Otro dice que debería ser «turn it off», y un tercero opina que ambas son correctas. El laboratorio tiene 8 mesones y una ducha de seguridad.",
  "¿Cuál explicación debe dar el docente para cerrar la discusión sobre la redacción de la norma?",
  ("escribir «turn it off»: con un frasal separable, el pronombre va entre el verbo y la partícula",
   "escribir «turn off it»: los verbos frasales se usan sin separar en cualquier caso",
   "ambas valen: con pronombre, el objeto puede ir antes o después de la partícula"),
  "A",
  ("Con «turn off», un sustantivo puede ir antes o después de la partícula, pero el pronombre va siempre en medio: «turn it off».",
   "Muchos frasales transitivos son separables, y con pronombre la separación es obligatoria; «turn off it» es incorrecto.",
   "La libertad de posición vale para sustantivos (turn off the burner / turn the burner off), no para pronombres."),
  ("Correcta", "Regla falsa", "Regla de sustantivos aplicada a pronombres"),
  "**La regla.** En los verbos frasales transitivos separables, el objeto sustantivo puede ir antes o después de la partícula («turn off the burner», «turn the burner off»), pero el pronombre objeto va obligatoriamente entre el verbo y la partícula: «turn it off», nunca «turn off it». **Interpretación.** La discusión mezcla una regla válida para sustantivos con el caso del pronombre. **En este caso.** El objeto es el pronombre «it», así que la norma debe decir «Please turn it off before you leave the lab». El número de mesones es relleno. **Las trampas.** Una opción niega la separabilidad; la otra extiende a los pronombres la libertad que solo tienen los sustantivos.",
  "Con pronombre, siempre en medio: turn it off.")

# 31
q("Vocabulario: formación de palabras con prefijos negativos", "ENA-formacion", 3, CGEL + "; " + SW,
  "La docente Luz Marina Tovar, de una institución educativa oficial de Neiva (Huila), diseña un ejercicio de formación de palabras para 34 estudiantes de grado 10.°. Al revisar el texto de opinión de Brayan encuentra: «The instructions were not clear and it was not possible to finish; the teacher was not patient.» Le pide reescribir los tres adjetivos con prefijos negativos. Brayan obtuvo 3,8 en el periodo anterior.",
  "¿Cuál serie de adjetivos con prefijo negativo debe aceptar la docente como correcta?",
  ("unclear, impossible, unpatient", "unclear, impossible, impatient", "inclear, impossible, impatient"),
  "B",
  ("«Unpatient» no existe: «patient» toma «im-», como «possible», porque el prefijo «in-» se asimila a «im-» ante /p/.",
   "Se usa «un-» con «clear», e «in-» asimilado como «im-» ante /p/ en «possible» y «patient»: impossible, impatient.",
   "«Inclear» no existe en inglés; el adjetivo negativo de «clear» se forma con «un-»: «unclear»."),
  ("Prefijo por analogía", "Correcta", "Prefijo por analogía"),
  "**La regla.** Los prefijos negativos más frecuentes son «un-» e «in-». «In-» cambia por asimilación a «im-» ante /p/, /b/ y /m/ (impossible, impatient, immature), a «il-» ante /l/ (illegal) y a «ir-» ante /r/ (irregular). La elección entre «un-» e «in-» depende de cada palabra y debe aprenderse con el léxico. **Interpretación.** La tarea combina una regla general (la asimilación de «in-») con la memoria léxica de qué base toma cada prefijo. **En este caso.** La serie correcta es «unclear, impossible, impatient». La nota de Brayan es relleno. **Las trampas.** Una opción extiende «un-» a «patient» por analogía con «unclear»; la otra extiende «in-» a «clear» por analogía con «impossible».",
  "Ante p, b, m: im-; clear toma un-.")

# 32
q("Vocabulario: formación de sustantivos con sufijos", "ENA-formacion", 2, CGEL,
  "En una institución educativa oficial de Villavicencio (Meta), el docente Jairo Baquero corrige ensayos de 36 estudiantes de grado 11.° sobre el futuro del departamento. Paula escribió: «The develop of the region depends on the educate of young people.» El docente le explica que en ambas posiciones se necesita un sustantivo abstracto y no un verbo. El ensayo debía tener entre 200 y 250 palabras.",
  "¿Cuál versión del ensayo usa la forma de sustantivo que corresponde en ambas posiciones?",
  ("The developer of the region depends on the educator of young people",
   "The develop of the region depends on the educational of young people",
   "The development of the region depends on the education of young people"),
  "C",
  ("Son sustantivos, pero de agente (-er, -or): la persona que desarrolla o educa, no el proceso; el sentido cambia.",
   "«Develop» sigue siendo verbo y «educational» es adjetivo; ninguno de los dos funciona después de «The… of».",
   "Los sufijos -ment y -tion forman sustantivos abstractos de proceso: «development» y «education»."),
  ("Sufijo de agente", "Clase de palabra equivocada", "Correcta"),
  "**La regla.** Los sufijos derivativos cambian la clase de palabra: -ment y -tion/-ion forman sustantivos de proceso o resultado (develop → development, educate → education); -er/-or forman sustantivos de agente (developer, educator); -al forma adjetivos (educational). **Interpretación.** Tras «The… of» se necesita un sustantivo, y además el que exprese la idea correcta: el proceso, no la persona. **En este caso.** La versión adecuada es «The development of the region depends on the education of young people». La extensión del ensayo es relleno. **Las trampas.** Una opción acierta la clase de palabra, pero no el significado; la otra deja un verbo y un adjetivo donde se necesitan sustantivos.",
  "Proceso: -ment, -tion; persona: -er, -or.")

# 33
q("Vocabulario: falsos amigos (actually)", "ENA-falsos", 3, SW + "; " + LE,
  "La docente Carolina Pinzón, de una institución educativa oficial de Málaga (Santander), revisa perfiles personales de 24 estudiantes de grado 9.° para un intercambio virtual con un colegio de Canadá. Tomás escribió: «Actually, I live in Duitama with my grandparents, but next year I'm moving to Tunja.» Tomás no quiere corregir ni contradecir nada; solo quiere decir dónde vive en este momento. El intercambio será por videollamada cada quince días.",
  "¿Qué debe señalar la docente sobre la palabra «Actually» en el perfil que escribió Tomás?",
  ("cambiarla por «Currently»: «actually» significa «en realidad», no «actualmente»",
   "mantenerla, porque «actually» traduce con exactitud el adverbio «actualmente»",
   "cambiarla por «Eventually», que en inglés indica una situación del momento actual"),
  "A",
  ("«Actually» introduce una corrección o un dato inesperado («en realidad»); para «actualmente» se usa «currently», «now» o «at the moment».",
   "Es un falso amigo: el parecido formal con «actualmente» no implica el mismo significado.",
   "«Eventually» es otro falso amigo: significa «al final, con el tiempo», no «actualmente» ni «eventualmente»."),
  ("Correcta", "Falso amigo", "Falso amigo"),
  "**La regla.** Los falsos amigos son palabras de forma parecida en dos lenguas con significados distintos. «Actually» significa «en realidad, de hecho» y suele introducir una corrección o una precisión; «actualmente» se dice «currently», «now» o «at present». «Eventually» significa «finalmente, con el tiempo». **Interpretación.** Tomás no corrige nada, solo informa su situación presente, de modo que «actually» transmite un matiz que no busca. **En este caso.** La oración natural es «Currently, I live in Duitama…» o «At the moment, I live in Duitama…». La frecuencia de las videollamadas es relleno. **Las trampas.** Ambos distractores caen en falsos amigos; el segundo, en uno distinto.",
  "actually = en realidad; currently = actualmente.")

# 34
q("Vocabulario: falsos amigos (assist, embarrassed)", "ENA-falsos", 3, SW + "; " + LE,
  "En una institución educativa oficial de Ocaña (Norte de Santander), el docente Alexander Pacheco revisa relatos de 28 estudiantes de grado 10.° sobre una experiencia en el colegio. Daniela escribió: «Yesterday I assisted to the parents' meeting with my mother. She was very embarrassed because she forgot her ID at the entrance.» Al preguntarle, Daniela explica que su mamá sintió vergüenza frente al vigilante. La reunión duró dos horas.",
  "¿Qué debe corregir el docente en el relato de Daniela, teniendo en cuenta lo que ella explicó?",
  ("ambas: «assisted to» por «attended to» y «embarrassed» por «ashamed»",
   "solo «assisted to», que debe ser «attended»; «embarrassed» está bien usado",
   "solo «embarrassed», porque es un falso amigo de «embarazada» y aquí no cabe"),
  "B",
  ("«Attended to» significa atender u ocuparse de algo; y «ashamed» indica una vergüenza moral, más fuerte que la que describe Daniela.",
   "«Assist» significa ayudar; asistir a un evento es «attend», sin «to». «Embarrassed» expresa bien la vergüenza que cuenta Daniela.",
   "«Embarrassed» sí es falso amigo de «embarazada», pero aquí significa «avergonzada», que es justo lo que Daniela quiere decir."),
  ("Sobrecorrección", "Correcta", "Falso amigo sospechado donde no aplica"),
  "**La regla.** «Assist» significa ayudar; «asistir a» un evento se dice «attend», verbo transitivo sin preposición («attend the meeting»). «Attend to» significa atender u ocuparse de algo. «Embarrassed» significa «avergonzado» y es falso amigo de «embarazada» («pregnant»). **Interpretación.** El docente debe distinguir el falso amigo que produce error de la palabra que solo parece riesgosa. **En este caso.** Daniela debe escribir «I attended the parents' meeting»; «she was very embarrassed» describe con exactitud la vergüenza de la madre. La duración de la reunión es relleno. **Las trampas.** Una opción corrige de más y cambia el sentido de las dos palabras; la otra sospecha un falso amigo en el único lugar donde la palabra está bien usada.",
  "attend a meeting; assist = ayudar; embarrassed = avergonzado.")

# 35
q("Vocabulario: falsos amigos (sensible, sensitive)", "ENA-falsos", 3, SW + "; " + LE,
  "La docente Elizabeth Murillo, de una institución educativa oficial de Buenaventura (Valle del Cauca), revisa descripciones de familiares de 32 estudiantes de grado 8.°. Valentina escribió: «My little sister is very sensible; she cries when someone shouts at her or when she sees a sad movie.» La docente también nota un buen uso de «when» en las dos cláusulas y quiere felicitarla por eso. La tarea tenía un mínimo de 60 palabras.",
  "¿Qué debe hacer la docente con la palabra «sensible» en la descripción de Valentina?",
  ("mantener «sensible», porque coincide en forma y en sentido con el adjetivo en español",
   "cambiarla por «sensitivity», porque después de «very» se necesita un sustantivo",
   "cambiarla por «sensitive», porque «sensible» en inglés significa «sensato»"),
  "C",
  ("Es un falso amigo: «sensible» en inglés describe a una persona sensata, con buen juicio, no a alguien que se conmueve fácilmente.",
   "Después de «very» y en función de atributo se necesita un adjetivo, no un sustantivo; «sensitivity» es el sustantivo.",
   "«Sensitive» es el adjetivo para quien se afecta o se conmueve con facilidad; «sensible» significa sensato o razonable."),
  ("Falso amigo", "Clase de palabra equivocada", "Correcta"),
  "**La regla.** «Sensitive» significa «sensible» (que se afecta, se conmueve o reacciona con facilidad); «sensible» significa «sensato», «razonable». El sustantivo de «sensitive» es «sensitivity», y el de «sensible», «good sense». **Interpretación.** La docente debe corregir el falso amigo sin perder de vista que la estructura de la oración está bien. **En este caso.** Valentina describe a una niña que llora con facilidad, así que la palabra es «sensitive»: «My little sister is very sensitive». El mínimo de palabras es relleno. **Las trampas.** Una opción acepta el falso amigo; la otra detecta que algo falla, pero propone un sustantivo donde se necesita un adjetivo.",
  "sensitive = sensible; sensible = sensato.")

# 36
q("Conectores: although y despite", "ENA-conectores", 3, SW + "; " + OCD,
  "El docente Iván Ospina, de una institución educativa oficial de Rionegro (Antioquia), revisa crónicas de 26 estudiantes de grado 10.° sobre una salida pedagógica a un parque natural. Juliana escribió: «Despite it was raining, the students went to the field trip and visited the waterfall.» El docente señala que en la primera parte hay dos problemas, uno de conector y otro de colocación. La salida tuvo un costo de 25.000 pesos por estudiante.",
  "¿Cuál versión corrige los dos problemas de la primera parte de la oración de Juliana?",
  ("Although it was raining, the students went on the field trip",
   "Despite of the rain, the students went on the field trip",
   "Despite it was raining, the students went on the field trip"),
  "A",
  ("«Although» introduce una cláusula con sujeto y verbo; además, en inglés se dice «go on a field trip», no «go to».",
   "Corrige la colocación, pero «despite of» no existe: se dice «despite the rain» o «in spite of the rain».",
   "Corrige la colocación, pero «despite» es preposición y no puede introducir una cláusula con sujeto y verbo."),
  ("Correcta", "Preposición añadida", "Corrección incompleta"),
  "**La regla.** «Although» y «even though» son conjunciones: van seguidas de una cláusula (sujeto + verbo). «Despite» e «in spite of» son preposiciones: van seguidas de un sustantivo o un gerundio («despite the rain») o de «the fact that» + cláusula. «Despite of» no existe. Además, la colocación es «go on a trip / field trip». **Interpretación.** La oración combina un error de conector y uno de colocación; la corrección debe atender ambos. **En este caso.** «Although it was raining, the students went on the field trip». El costo de la salida es relleno. **Las trampas.** Una opción mezcla «despite» con «of»; la otra corrige solo la colocación.",
  "although + cláusula; despite + sustantivo; go on a trip.")

# 37
q("Conectores: adición frente a contraste", "ENA-conectores", 3, SW + "; " + LG,
  "En una institución educativa oficial de Santa Rosa de Cabal (Risaralda), la docente Ángela Marín revisa párrafos argumentativos de 30 estudiantes de grado 11.° sobre las redes sociales. Simón escribió: «Social media helps students share resources for their projects. On the other hand, it allows them to contact their teachers quickly.» El párrafo debía defender una sola postura, a favor, con tres argumentos. La docente usa una rúbrica de coherencia y cohesión.",
  "¿Qué ajuste debe proponer la docente sobre el conector «On the other hand» en el párrafo de Simón?",
  ("mantenerlo, porque presenta una segunda idea dentro del mismo párrafo",
   "cambiarlo por «In addition», porque la segunda oración suma otra ventaja",
   "cambiarlo por «However», porque marca mejor el paso entre dos oraciones"),
  "B",
  ("«On the other hand» no introduce cualquier segunda idea: anuncia un contraste, y aquí ambas oraciones son ventajas.",
   "La segunda oración añade otro argumento a favor; un conector de adición como «In addition» o «Moreover» expresa esa relación.",
   "«However» también expresa contraste; cambia el conector, pero mantiene la relación lógica equivocada."),
  ("Función del conector mal entendida", "Correcta", "Contraste donde hay adición"),
  "**La regla.** Los conectores expresan relaciones lógicas: adición (in addition, moreover, furthermore, also), contraste (however, on the other hand, nevertheless), causa y consecuencia (therefore, as a result). «On the other hand» presenta el otro lado de una comparación o una idea que contrasta con la anterior. **Interpretación.** El error de Simón es frecuente: usa un conector por su posición en el texto y no por la relación de sentido. **En este caso.** Ambas oraciones son ventajas de las redes sociales; la relación es de adición, así que corresponde «In addition» o «Moreover». La rúbrica es relleno. **Las trampas.** Una opción defiende el conector por su posición; la otra lo cambia por otro conector de contraste.",
  "Si suma, adición; si contrasta, contraste: el conector sigue a la lógica.")

# 38
q("Pronunciación: terminación -ed", "ENA-pron-ed", 3, ROACH + "; " + CM,
  "El docente Mauricio Salamanca, de una institución educativa oficial de La Dorada (Caldas), trabaja pronunciación con 35 estudiantes de grado 9.° a partir de una canción. Al leer en voz alta «She watched the video and laughed», Esteban pronuncia «watched» con dos sílabas, /ˈwɒtʃɪd/, y «laughed» como /ˈlɑːfɪd/. El docente tiene parlantes nuevos en el aula y quiere dar una explicación de la regla que el grupo pueda aplicar a otros verbos.",
  "¿Cuál explicación de la pronunciación de la terminación -ed debe dar el docente al grupo?",
  ("la terminación suena /ɪd/ siempre que la base termina en consonante sorda, como «watch»",
   "la terminación suena /d/ en todos los verbos regulares cuya base termina en consonante",
   "la terminación suena /ɪd/ solo tras /t/ o /d/; tras otra consonante sorda, suena /t/"),
  "C",
  ("Las sordas como /tʃ/ o /f/ producen /t/, no /ɪd/; la sílaba extra solo aparece tras /t/ o /d/ (wanted, needed).",
   "Tras consonante sorda la terminación se ensordece: «watched» /wɒtʃt/ y «laughed» /lɑːft/ terminan en /t/.",
   "-ed suena /ɪd/ tras /t/ o /d/, /t/ tras sonido sordo y /d/ tras sonido sonoro: /wɒtʃt/, /lɑːft/."),
  ("Regla aplicada fuera de contexto", "Sobregeneralización", "Correcta"),
  "**La regla.** La terminación -ed tiene tres realizaciones: /ɪd/ cuando la base termina en /t/ o /d/ (wanted, needed); /t/ cuando termina en otro sonido sordo como /p/, /k/, /f/, /s/, /ʃ/, /tʃ/ (stopped, watched, laughed); y /d/ cuando termina en un sonido sonoro, incluidas las vocales (played, called). Lo que cuenta es el sonido final, no la letra. **Interpretación.** El hispanohablante tiende a pronunciar todas las letras y añade una sílaba que el inglés no tiene. **En este caso.** «Watched» se pronuncia /wɒtʃt/ y «laughed» /lɑːft/, con una sola sílaba. Los parlantes nuevos son relleno. **Las trampas.** Una opción asocia la sílaba extra con todas las sordas; la otra asigna /d/ a toda consonante.",
  "-ed: /ɪd/ tras t o d; /t/ tras sorda; /d/ tras sonora.")

# 39
q("Pronunciación: terminación -s/-es", "ENA-pron-s", 1, ROACH + "; " + CM,
  "La docente Marta Lucía Gómez, de una institución educativa oficial de Cartago (Valle del Cauca), prepara un juego de pronunciación para 30 estudiantes de grado 7.° con tarjetas de verbos en tercera persona. Quiere un grupo de tres verbos que sirva de ejemplo de la terminación /ɪz/ y lo pondrá en una cartelera del salón. Tiene 45 tarjetas impresas y las clasificará por colores.",
  "¿En cuál grupo de verbos la terminación -s/-es se pronuncia /ɪz/ en las tres palabras?",
  ("watches, buses, fixes", "watches, makes, plays", "pushes, cakes, roses"),
  "A",
  ("Las tres bases terminan en sibilante (/tʃ/, /s/, /ks/), y tras sibilante la terminación se pronuncia /ɪz/.",
   "Solo «watches» lleva /ɪz/; «makes» termina en /s/ (tras /k/ sorda) y «plays» en /z/ (tras vocal).",
   "«Pushes» y «roses» llevan /ɪz/, pero «cakes» termina en /s/, porque /k/ es sorda y no sibilante."),
  ("Correcta", "Mezcla de realizaciones", "Mezcla de realizaciones"),
  "**La regla.** La terminación -s/-es tiene tres realizaciones: /ɪz/ tras sibilantes (/s/, /z/, /ʃ/, /ʒ/, /tʃ/, /dʒ/), como en watches, buses, fixes, roses; /s/ tras otros sonidos sordos (makes, cakes, cats); y /z/ tras sonidos sonoros y vocales (plays, dogs). **Interpretación.** La regla se aplica igual al plural, a la tercera persona y al genitivo sajón. **En este caso.** Solo el grupo «watches, buses, fixes» tiene /ɪz/ en las tres palabras: «fixes» termina en /ks/, cuyo último sonido es la sibilante /s/. El número de tarjetas es relleno. **Las trampas.** Los otros grupos mezclan palabras con /ɪz/ con otras que terminan en /s/ o /z/.",
  "Sibilante al final: /ɪz/.")

# 40
q("Pronunciación: acento de palabra en derivadas", "ENA-acento", 3, ROACH + "; " + WELLS,
  "En una institución educativa oficial de Popayán (Cauca), el docente Sebastián Muñoz trabaja un proyecto de fotografía con 25 estudiantes de grado 10.°. Al presentar, Juan Pablo dice «photographer» con el acento en la primera sílaba, igual que en «photograph», y luego «photographic» también con acento inicial. El docente quiere explicar el patrón que siguen estas palabras derivadas; las fotos se exhibirán en un claustro del centro histórico.",
  "¿Cuál explicación del acento en esta familia de palabras debe dar el docente a Juan Pablo?",
  ("el acento se queda en la primera sílaba en toda la familia de palabras derivadas",
   "con -er el acento pasa a «-to-», y con -ic, a la sílaba anterior al sufijo",
   "el acento va siempre en la penúltima sílaba, como en la mayoría del español"),
  "B",
  ("Solo «PHOtograph» lleva el acento en la primera sílaba; los sufijos -er e -ic lo desplazan.",
   "Se dice «PHOtograph», «phoTOgrapher» y «photoGRAphic»: -ic atrae el acento a la sílaba inmediatamente anterior.",
   "La penúltima solo coincide en «photoGRAphic»; en «PHOtograph» y «phoTOgrapher» el acento cae en otra sílaba."),
  ("Patrón de la base generalizado", "Correcta", "Interferencia del español"),
  "**La regla.** En inglés, algunos sufijos desplazan el acento de la base. Los sufijos -ic y -ion atraen el acento a la sílaba inmediatamente anterior (photoGRAphic, eduCAtion); en la familia de «photograph», -er e -y lo llevan a la segunda sílaba (phoTOgrapher, phoTOgraphy). **Interpretación.** El acento de palabra no se conserva automáticamente en las derivadas, y una sílaba acentuada en el lugar equivocado afecta la inteligibilidad más que un sonido aislado. **En este caso.** Juan Pablo debe decir «phoTOgrapher» y «photoGRAphic». El lugar de la exposición es relleno. **Las trampas.** Una opción generaliza el acento de la base; la otra aplica la tendencia llana del español, que solo coincide en una de las palabras.",
  "PHOtograph, phoTOgrapher, photoGRAphic: el sufijo mueve el acento.")

# 41
q("Pronunciación: pares mínimos /ɪ/ e /iː/", "ENA-pares", 3, ROACH + "; " + LE,
  "La docente Natalia Arango, de una institución educativa oficial de Magangué (Bolívar), escucha a 31 estudiantes de grado 8.° en una actividad oral sobre su barrio. Varios dicen «I want to live here forever» de modo que «live» suena como «leave», y un visitante extranjero entendió que querían irse. La docente quiere preparar una actividad de pares mínimos de 15 minutos dirigida a ese problema; la actividad se hará en el patio, bajo un palo de mango.",
  "¿Qué par mínimo y qué justificación se ajustan al problema que detectó la docente?",
  ("usar «ship – chip», porque el problema está en la consonante con que empieza la palabra",
   "usar «live – life», porque el problema está en la consonante final de la palabra",
   "usar «live – leave», porque el español tiene una sola /i/ frente a /ɪ/ e /iː/"),
  "C",
  ("/ʃ/ y /tʃ/ también se confunden, pero el problema detectado es la vocal, no la consonante inicial.",
   "«Live – life» contrasta /ɪ/ con /aɪ/ y /v/ con /f/; no aísla el rasgo que causa la confusión.",
   "El par aísla la oposición /ɪ/ – /iː/, que el español no distingue y que cambia el significado entre «live» y «leave»."),
  ("Sonido que no es el problema", "Par que no aísla el rasgo", "Correcta"),
  "**La regla.** Un par mínimo es un par de palabras que se diferencian en un solo sonido y sirve para trabajar una oposición concreta. El inglés distingue /ɪ/ (live, ship, sit) e /iː/ (leave, sheep, seat), mientras que el español tiene una sola vocal /i/, por lo que el hispanohablante tiende a asimilar ambas. **Interpretación.** Para que la actividad sea útil, el par debe aislar el rasgo que produce el malentendido. **En este caso.** La confusión entre «live» y «leave» es vocálica: el par «live – leave» (y otros como «ship – sheep» o «fill – feel») trabaja justo esa oposición. El lugar de la actividad es relleno. **Las trampas.** Los distractores proponen pares reales, pero de oposiciones que no causan este problema o que mezclan varios rasgos.",
  "Para la vocal corta y la larga: live – leave, ship – sheep.")

# 42
q("Pronunciación: /s/ + consonante al inicio", "ENA-pron-inicial", 2, ROACH + "; " + LE,
  "En una institución educativa oficial de Facatativá (Cundinamarca), el docente Hugo Rodríguez graba a 28 estudiantes de grado 9.° presentándose en un video. Muchos dicen /esˈkuːl/ por «school», /esˈtjuːdənt/ por «student» y /esˈpeɪn/ por «Spain». El docente nota que el resto de la pronunciación es comprensible y quiere atender este rasgo en una sesión de 20 minutos; los videos se suben al aula virtual de la institución.",
  "¿Qué rasgo de pronunciación debe trabajar el docente en esa sesión y cuál es su origen?",
  ("la /e/ que se añade ante /s/ + consonante, que en español no inicia sílaba",
   "la /s/ de esas palabras, porque en muchas variedades del español se aspira",
   "la vocal larga /uː/ de «school», porque el español no tiene vocales largas"),
  "A",
  ("El español no admite /s/ + consonante al inicio de sílaba y añade una /e/ de apoyo; ese grupo consonántico es lo que hay que trabajar.",
   "La aspiración de /s/ al final de sílaba existe en algunas variedades, pero aquí la /s/ se pronuncia; lo añadido es la /e/ inicial.",
   "La longitud vocálica es otro tema; el error común a «school», «student» y «Spain» es la vocal añadida al inicio."),
  ("Correcta", "Rasgo real, caso equivocado", "Rasgo ajeno al error"),
  "**La regla.** El inglés permite grupos consonánticos iniciales con /s/ (/sk/, /st/, /sp/, /sm/), mientras que el español no admite /s/ + consonante al inicio de sílaba y resuelve el grupo con una vocal de apoyo (escuela, estudiante, España). Esta epéntesis es uno de los rasgos más reconocibles del inglés de los hispanohablantes. **Interpretación.** Al buscar el patrón común de las tres palabras, el rasgo aparece con claridad. **En este caso.** El docente puede trabajar la /s/ sostenida, el encadenamiento con la palabra anterior («my school», «this student») y frases con grupos /s/ + consonante. El aula virtual es relleno. **Las trampas.** Un distractor atribuye el error a la aspiración de la /s/, que se da en otra posición; el otro se centra en una vocal que no es la fuente del error común.",
  "School no empieza por e: /s/ + consonante sin vocal de apoyo.")

# 43
q("Pronunciación: entonación de las colas de pregunta", "ENA-entonacion", 3, ROACH + "; " + CM,
  "La docente Sonia Bermúdez, de una institución educativa oficial de Turbo (Antioquia), modela diálogos con 33 estudiantes de grado 10.°. En un guion, Camilo ve a su amiga con el uniforme de la banda y, seguro de la respuesta, le dice: «You're playing at the parade tomorrow, aren't you?» Los estudiantes leen todas las colas de pregunta con entonación ascendente. El desfile es por el aniversario del municipio y la banda tiene 40 integrantes.",
  "¿Qué entonación debe modelar la docente en la cola «aren't you?» del guion y por qué razón?",
  ("ascendente, porque toda pregunta en inglés sube al final, igual que en español",
   "descendente, porque Camilo busca confirmar algo que ya da por cierto",
   "plana, porque las colas de pregunta no esperan ninguna respuesta del oyente"),
  "B",
  ("No toda pregunta sube: las de wh- suelen bajar, y la cola baja cuando el hablante está seguro y solo pide confirmación.",
   "Con la cola descendente el hablante pide confirmación de algo que cree cierto; Camilo ve el uniforme y está seguro.",
   "Las colas de pregunta sí esperan respuesta (de confirmación o de información); su entonación marca cuál de las dos se espera."),
  ("Regla general donde rige la excepción", "Correcta", "Regla inventada"),
  "**La regla.** La cola de pregunta («question tag») puede pronunciarse con entonación descendente, cuando el hablante está bastante seguro y busca confirmación o acuerdo, o ascendente, cuando de verdad duda y pide información. **Interpretación.** El guion da la clave: Camilo ve a su amiga con el uniforme de la banda y está seguro de la respuesta. **En este caso.** La cola «aren't you?» debe modelarse con entonación descendente, porque Camilo pide confirmación de lo que ya da por cierto. La cantidad de integrantes de la banda es relleno. **Las trampas.** Una opción aplica la idea de que toda pregunta sube al final; la otra afirma que las colas no esperan respuesta y les asigna una entonación plana sin sustento.",
  "Cola que baja: confirmo lo que sé; cola que sube: pregunto de verdad.")

# 44
q("Pronunciación: formas débiles en el habla conectada", "ENA-habla-conectada", 3, ROACH + "; " + CM,
  "El docente Diego Carvajal, de una institución educativa oficial de Zipaquirá (Cundinamarca), aplica un ejercicio de escucha a 29 estudiantes de grado 11.° en el que hablantes nativos dicen si pueden o no asistir a una reunión. Muchos confunden «I can come on Friday» con «I can't come on Friday», porque esperan oír la /t/ final. El audio dura cuatro minutos y fue grabado en un estudio. El docente quiere darles una pista fiable para distinguir las dos formas.",
  "¿Qué pista debe dar el docente para distinguir «can» y «can't» en el habla corrida?",
  ("fijarse en la /t/ final de «can't», que siempre se oye con claridad en la frase",
   "fijarse en «can», que en la afirmativa lleva acento fuerte y vocal plena",
   "fijarse en que «can» afirmativo suele ser débil, /kən/, y «can't» va acentuado"),
  "C",
  ("En el habla corrida la /t/ de «can't» a menudo no se libera o se pierde ante consonante, por eso no es una pista fiable.",
   "Es al revés: en la afirmativa, ante un verbo, «can» suele ir átono con forma débil; la forma plena se usa con énfasis o al final.",
   "En la afirmativa, «can» suele reducirse a /kən/ y el acento recae en el verbo; «can't» conserva la vocal plena y el acento."),
  ("Rasgo poco fiable", "Patrón invertido", "Correcta"),
  "**La regla.** Muchas palabras funcionales tienen forma débil en el habla corrida. «Can» afirmativo antes de un verbo suele pronunciarse /kən/, sin acento, y el acento recae en el verbo principal («I can COME»). «Can't» conserva su vocal plena (/kɑːnt/ en británico, /kænt/ en americano) y suele llevar acento («I CAN'T come»); su /t/ final a menudo no se libera. **Interpretación.** La pista fiable no es la consonante final, sino el ritmo: la vocal y el acento de la sílaba. **En este caso.** El docente debe enseñar a escuchar si «can» es débil o fuerte. La duración del audio y el estudio de grabación son relleno. **Las trampas.** Una opción se apoya en la /t/, que a menudo no se oye; la otra invierte el patrón de acento.",
  "can débil /kən/; can't fuerte: escucha la vocal, no la t.")

# 45
q("Análisis de errores: interferencia del español", "ENA-interferencia", 3, SW + "; " + LE,
  "La docente Ingrid Valencia, de una institución educativa oficial de Ibagué (Tolima), revisa textos de 34 estudiantes de grado 9.° sobre el gobierno escolar. Andrés Felipe escribió: «Is a big responsibility to vote in the student elections when you have 14 years.» La docente identifica dos interferencias del español en la misma oración y quiere corregir ambas. Las elecciones de personero se harán en marzo, durante la jornada de la mañana.",
  "¿Cuál versión corrige las dos interferencias del español en la oración de Andrés Felipe?",
  ("It is a big responsibility to vote in the student elections when you are 14",
   "Is a big responsibility to vote in the student elections when you are 14",
   "It is a big responsibility to vote in the student elections when you have 14 years"),
  "A",
  ("El inglés exige un sujeto expreso, aquí el sujeto vacío «it», y expresa la edad con «be»: «when you are 14».",
   "Corrige la edad, pero deja el verbo sin sujeto; en inglés «is» necesita el sujeto «it» al inicio.",
   "Añade el sujeto «it», pero conserva el calco «have 14 years»; la edad se expresa con «be» (are 14 o are 14 years old)."),
  ("Correcta", "Corrección incompleta", "Corrección incompleta"),
  "**La regla.** El inglés no es una lengua de sujeto omitido: toda cláusula finita necesita sujeto expreso, y cuando no hay un participante se usa un sujeto vacío («It is important…», «It's raining»). Además, la edad se expresa con «be»: «I am 14», «I am 14 years old», no con «have». **Interpretación.** Ambos errores vienen del español, que omite el sujeto («Es una gran responsabilidad») y expresa la edad con «tener». **En este caso.** La versión correcta es «It is a big responsibility to vote… when you are 14». La fecha y la jornada de las elecciones son relleno. **Las trampas.** Cada distractor corrige solo una interferencia, por lo que ambos parecen parcialmente válidos.",
  "Siempre un sujeto (it si no hay otro); la edad va con be.")

json.dump(Q, open("/home/user/nuevas_en/ENA.json", "w"), ensure_ascii=False, indent=1)
print(len(Q))
