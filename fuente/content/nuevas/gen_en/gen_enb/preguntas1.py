MCER20 = "Consejo de Europa (2020), MCER Volumen complementario, escalas de comprensión de lectura"
MCER20A = "Consejo de Europa (2020), MCER Volumen complementario, escalas de comprensión auditiva"
Q = []
def q(s, tema, fam, preg, opts, exps, tipos, just, rec, dif, fuente, v=True):
    Q.append(dict(s=s, tema=tema, fam=fam, preg=preg, opts=opts, exps=exps, tipos=tipos, just=just, rec=rec, dif=dif, fuente=fuente, v=v))

# ---------- T1 abejas
q(1, "Comprensión de lectura: idea principal", "ENB-idea-principal",
  "Which statement best expresses the main idea of the text that Liliana will use with her group?",
  ["Planting flowers helps pollinators more than adding hives, which can harm wild bees",
   "City hives should be banned because honeybees destroy the flowers wild bees need",
   "Urban honey sells well, which is why rooftop beekeeping keeps spreading in big cities"],
  ["Recoge la tesis completa del autor: la competencia de las colmenas con las abejas nativas y la conclusión de que sembrar flores ayuda más.",
   "El texto rechaza expresamente la prohibición («None of this means city hives should be banned») y no dice que las abejas destruyan flores.",
   "Es un argumento de los partidarios en el primer bloque del texto, no la idea que el autor defiende al final."],
  ["Conclusión extrema que el texto descarta", "Detalle tomado por idea principal"],
  "**La regla.** La idea principal de un texto argumentativo es la tesis que el autor sostiene; suele aparecer después de un giro adversativo (however, yet) y se confirma en la conclusión. Los argumentos ajenos que el autor presenta para matizarlos no son la idea principal. **Interpretación.** Hay que separar lo que dicen los partidarios de la apicultura urbana de lo que concluye el autor. **En este caso.** El texto abre con las ventajas que citan los defensores, gira con «However» hacia la advertencia de los ecólogos y cierra recomendando sembrar árboles y arbustos con flores en lugar de sumar colmenas. **Las trampas.** Una opción convierte la cautela en prohibición, que el autor rechaza de forma explícita; otra toma por tesis el argumento de los partidarios sobre la venta de miel. Que el grupo tenga promedio B1 o que el texto sirva a un proyecto transversal no cambia la respuesta.",
  "La idea principal es lo que concluye el autor, no lo que dicen otros antes del «however».",
  3, MCER20 + " (Leer para informarse y argumentar: reconocer la línea argumental); análisis del texto")

q(1, "Comprensión de lectura: actitud del autor", "ENB-actitud-autor",
  "¿Qué actitud del autor hacia la apicultura urbana revela el texto, tomado en su conjunto y no por frases aisladas?",
  ["Cautious: it accepts some benefits but questions the trend",
   "Hostile: it rejects the trend and wants hives removed",
   "Enthusiastic: it praises the trend with minor reservations"],
  ["El autor reconoce beneficios («looks like pure good news»), recoge la advertencia de los ecólogos y propone otra medida: es una cautela crítica.",
   "Contradice «None of this means city hives should be banned»: el autor no pide retirar las colmenas.",
   "Las reservas no son menores: ocupan la mayor parte del texto y llevan a recomendar sembrar flores en vez de sumar colmenas."],
  ["Exageración de la postura", "Lectura limitada al primer párrafo"],
  "**La regla.** La actitud del autor se infiere del texto completo: de la proporción entre argumentos a favor y en contra, de las expresiones evaluativas y de la conclusión, no de una frase aislada. **Interpretación.** Expresiones como «at first glance» y «looks like» anuncian que la buena impresión inicial va a ser matizada. **En este caso.** El autor concede beneficios, dedica la mayor parte del texto a los riesgos para las abejas nativas, descarta la prohibición y recomienda sembrar flores; su postura es cautelosa y crítica, no hostil ni entusiasta. **Las trampas.** Quien lee solo el comienzo elige el entusiasmo; quien se queda con la advertencia de los ecólogos elige la hostilidad, que el autor niega con «None of this means… banned».",
  "«At first glance… looks like» casi siempre anuncia un «pero»: la actitud está en lo que viene después.",
  3, MCER20 + " (B2: reconocer cuándo un texto busca convencer y con qué postura); análisis del texto")

q(1, "Cohesión: referencia pronominal", "ENB-referencia",
  "In the sentence “It does suggest that planting more flowering trees and shrubs would do more for pollinators…”, “It” refers to…",
  ["the evidence that hives compete with wild bees for flowers",
   "the idea of banning hives from city rooftops altogether",
   "the number of hives counted in the study district"],
  ["«It» retoma «this» de la oración anterior («None of this…»), que encapsula los hallazgos sobre la competencia y la caída de visitas de abejas silvestres.",
   "La prohibición es justamente lo que la oración anterior niega; no puede ser lo que «sugiere» sembrar más flores.",
   "El número de colmenas es un dato dentro de la evidencia, no lo que se retoma; un número aislado no sugiere una política."],
  ["Antecedente cercano pero equivocado", "Detalle en lugar del conjunto"],
  "**La regla.** Los pronombres it y this pueden remitir no a un sustantivo sino a todo un segmento previo (referencia extendida o encapsuladora, Halliday y Hasan, 1976); el antecedente se identifica por coherencia semántica con el verbo, no por cercanía. **Interpretación.** «It» es correferente con «this» de «None of this means…», y ambos resumen lo expuesto antes. **En este caso.** Lo que «no significa prohibir» pero «sí sugiere sembrar flores» es la evidencia de que las colmenas compiten con las abejas silvestres. **Las trampas.** «Banned» es la palabra más cercana, pero es lo que se niega; el número de colmenas es solo una pieza de la evidencia. El promedio B1 del grupo y el proyecto transversal son datos de relleno.",
  "Antes de buscar el sustantivo más cercano, pregunte qué idea puede hacer lo que dice el verbo.",
  3, "Halliday y Hasan (1976), Cohesion in English (referencia extendida); análisis del texto")

# ---------- T2 correo Hannah
q(2, "Pragmática: acto de habla en un correo", "ENB-acto-propuesta",
  "¿Qué hace principalmente Hannah con este correo, si se lo considera como un acto comunicativo completo?",
  ["propone una videollamada sin presionar y deja abierta otra opción",
   "confirma una videollamada ya acordada para el jueves después de las 2",
   "agradece los carteles y da por cerrado el intercambio del periodo"],
  ["«I was wondering whether…», «no pressure at all» y «we could always…» forman una propuesta atenuada con una alternativa: intercambiar videos grabados.",
   "Nada está acordado: «would work best for us» y «Let me know what you think» muestran que el jueves es solo una sugerencia.",
   "El agradecimiento es un preámbulo; el correo no cierra el intercambio, al contrario, busca ampliarlo con una llamada o con videos."],
  ["Propuesta leída como acuerdo", "Preámbulo tomado por propósito"],
  "**La regla.** El propósito de un mensaje se identifica por el acto de habla dominante, no por el primer enunciado: los agradecimientos iniciales suelen preparar la petición o la propuesta (Searle, 1975, actos de habla indirectos). **Interpretación.** Fórmulas como «I was wondering whether…» realizan una propuesta indirecta y cortés. **En este caso.** Hannah agradece los carteles, propone una videollamada antes del fin del periodo, sugiere los jueves, ofrece la alternativa de los videos y pide la opinión de Marcela. **Las trampas.** Leer «Thursdays after 2 pm» como cita ya acordada ignora «would work best» y «Let me know»; tomar el agradecimiento como propósito confunde el preámbulo con el núcleo. La conexión de la sede de Quibdó es un dato de relleno.",
  "En un correo, busque el «I was wondering…»: ahí suele estar el propósito, no en el «thanks».",
  3, "Searle (1975), actos de habla indirectos; " + MCER20 + " (Leer correspondencia)")

q(2, "Pragmática: cortesía y atenuación", "ENB-cortesia",
  "¿Con qué fin pragmático escribe Hannah «so no pressure at all» justo después de mencionar el horario apretado de Marcela?",
  ["reducir la imposición para que Marcela pueda declinar sin incomodidad",
   "indicar que a su grupo británico la llamada no le interesa demasiado",
   "advertir que el plazo es corto y que la decisión debe tomarse de inmediato"],
  ["Es una estrategia de cortesía negativa: reconoce las limitaciones de la otra persona y le deja libertad de responder que no.",
   "El resto del correo muestra interés (los estudiantes ya aprenden español, se ofrecen alternativas); la frase no resta importancia a la llamada.",
   "Dice lo contrario: «no pressure» quita urgencia; el fin del periodo marca un marco temporal, no una exigencia inmediata."],
  ["Atenuación leída como desinterés", "Sentido invertido"],
  "**La regla.** En la teoría de la cortesía (Brown y Levinson, 1987), las estrategias de cortesía negativa reducen la imposición sobre el destinatario: reconocen sus limitaciones, dan opciones y evitan presionar. **Interpretación.** Una atenuación no expresa desinterés del hablante, sino respeto por la libertad del otro. **En este caso.** Hannah menciona el horario apretado de Marcela y añade «no pressure at all»; luego ofrece una alternativa más sencilla (videos). Todo apunta a facilitar un posible «no». **Las trampas.** Interpretar la atenuación como falta de interés contradice el entusiasmo del resto del correo; leerla como urgencia invierte su sentido. El tamaño del grupo de 9.° no interviene.",
  "«No pressure» no significa «no me importa»: significa «puede decir que no».",
  3, "Brown y Levinson (1987), Politeness: Some Universals in Language Usage")

# ---------- T3 anuncio
q(3, "Comprensión auditiva: información específica", "ENB-escucha-detalle",
  "According to the announcement, what should a passenger holding a ticket for the 11:15 bus to Riverton do?",
  ["Go to bay 12 and take the 10:45 bus without paying more",
   "Wait at bay 4, since only the 10:45 bus has been moved to bay 12",
   "Pay a small fee to change to the earlier bus at bay 12"],
  ["El servicio de las 11:15 se canceló; sus pasajeros pueden tomar el de las 10:45 «at no extra cost», que ahora sale del andén 12.",
   "No habrá bus a las 11:15 porque fue cancelado; esperar en el andén 4 deja al pasajero sin transporte.",
   "El anuncio dice expresamente «at no extra cost»: no hay que pagar ningún recargo."],
  ["Dato cierto mal combinado", "Detalle contradicho por el texto"],
  "**La regla.** En la escucha de información específica, la respuesta suele exigir combinar dos datos del audio: aquí, el cambio de andén y la cancelación del servicio posterior. **Interpretación.** Las expresiones «may board… at no extra cost» y «has been cancelled» son las claves que el oyente debe retener. **En este caso.** El bus de las 10:45 sale ahora del andén 12, y los pasajeros del de las 11:15, que fue cancelado, pueden subir a él sin pagar más. **Las trampas.** Una opción aplica bien el cambio de andén pero olvida la cancelación; otra inventa un recargo que el anuncio niega. El cierre de la cafetería a las 11 es un dato de relleno, colocado a propósito para distraer.",
  "En un anuncio, el dato decisivo casi siempre está en el «because/as…» que explica el cambio.",
  2, MCER20A + " (Comprender anuncios e instrucciones); análisis del texto")

q(3, "Didáctica de la escucha: tarea según propósito", "ENB-tarea",
  "Fabián quiere que el grupo practique la escucha selectiva de información con este audio. ¿Qué tarea se ajusta mejor a ese propósito?",
  ["completar una tabla con hora, destino, andén y cambio mientras escuchan",
   "transcribir el anuncio palabra por palabra antes de comentar su contenido",
   "escuchar una vez y escribir un resumen libre de lo que recuerden del audio"],
  ["Una tabla de transferencia de información dirige la atención a los datos clave (hora, andén, cancelación) y permite verificar la escucha selectiva.",
   "El dictado completo trabaja la decodificación palabra por palabra, no la selección de la información relevante que pide el propósito.",
   "Un resumen libre apunta a la comprensión global y a la memoria; no obliga a localizar los datos específicos del anuncio."],
  ["Tarea de otra destreza", "Propósito de escucha equivocado"],
  "**La regla.** La tarea de escucha debe corresponder al propósito: la escucha selectiva (para información específica) se trabaja con tareas que piden localizar y registrar datos concretos, como tablas o formularios de transferencia de información. **Interpretación.** El MCER distingue entre comprender la idea general, los detalles y la información específica de anuncios. **En este caso.** El anuncio contiene datos discretos (servicio, hora, andén, cancelación, costo) que caben en una tabla; completarla mientras escuchan es la tarea más ajustada. **Las trampas.** La transcripción literal es válida para otros fines, pero no entrena la selección; el resumen libre trabaja la comprensión global. Que el audio lo haya grabado un colega nativo no cambia la elección.",
  "Escucha selectiva = buscar datos concretos; la tabla es su herramienta natural.",
  3, MCER20A + " (Comprender anuncios e instrucciones)")

# ---------- T4 hotel
q(4, "Pragmática: acto de habla indirecto", "ENB-acto-indirecto",
  "Al decir «Excuse me, it's a bit chilly in room 214», ¿qué acto de habla realiza principalmente el huésped en esta conversación?",
  ["una petición indirecta de que se solucione el problema de la habitación",
   "un comentario sobre el clima para iniciar una conversación amable",
   "una queja formal con la que exige la devolución de lo que pagó por la noche"],
  ["La forma es una afirmación, pero en recepción funciona como petición: la recepcionista lo entiende así y ofrece dos soluciones.",
   "No es charla trivial: habla de su habitación, no del clima, y la respuesta de la recepcionista confirma que se interpretó como problema.",
   "«A bit chilly» y «Excuse me» atenúan el enunciado; no hay exigencia de reembolso ni tono formal de reclamo."],
  ["Lectura literal de la forma", "Intensidad exagerada del acto"],
  "**La regla.** En un acto de habla indirecto la forma gramatical (una afirmación) no coincide con la función (una petición); el oyente infiere la función por el contexto y por las condiciones de la situación (Searle, 1975). **Interpretación.** La respuesta del interlocutor es una buena prueba de cómo se interpretó el enunciado. **En este caso.** El huésped describe una condición de su habitación ante quien puede resolverla; la recepcionista se disculpa y ofrece cambiar de piso o llevar un calentador, es decir, lo trata como petición. **Las trampas.** Tomarlo como comentario del clima es quedarse en la forma; tomarlo como reclamo formal exagera la fuerza de un enunciado atenuado («a bit»). El convenio del colegio con un hotel es dato de relleno.",
  "Si la respuesta es una solución, el enunciado era una petición, aunque tuviera forma de afirmación.",
  3, "Searle (1975), actos de habla indirectos")

q(4, "Comprensión de diálogo: inferencia", "ENB-inferencia",
  "Why does the guest choose the extra heater instead of moving to a room on the third floor? Choose the answer the dialogue supports.",
  ["Moving would mean packing up the things already put away",
   "The third floor has the same problem with the heating",
   "The receptionist says the heater is the better of the two options"],
  ["«I've already unpacked» explica la preferencia: cambiar de habitación obligaría a empacar de nuevo.",
   "El problema se ubica en el segundo piso («on the second floor»); por eso el tercero se ofrece como solución.",
   "La recepcionista presenta dos opciones con «or», sin recomendar ninguna."],
  ["Dato contradicho por el texto", "Recomendación inexistente"],
  "**La regla.** Una inferencia válida en un diálogo se apoya en lo que el hablante dice y en su relación con lo que se le ofrece; no se completa con suposiciones externas. **Interpretación.** La razón de una elección suele aparecer justo después de ella, a menudo tras una raya o un conector implícito. **En este caso.** El huésped acepta el calentador y añade «I've already unpacked»: la mudanza implicaría volver a empacar. **Las trampas.** Afirmar que el tercer piso tiene el mismo problema contradice «on the second floor»; atribuir una recomendación a la recepcionista ignora que solo ofrece dos alternativas coordinadas con «or». El número de estudiantes y el convenio con el hotel no intervienen.",
  "La razón de una elección suele venir pegada a ella: lea lo que sigue a la raya.",
  2, MCER20A + " (Comprender la interacción entre hablantes); análisis del texto")

# ---------- T5 reseña
q(5, "Lectura crítica: ironía", "ENB-ironia",
  "¿Qué función cumple la primera oración de la reseña, «If you enjoy waiting, The Copper Pan will not disappoint»?",
  ["critica con ironía la larga espera fingiendo que es un atractivo",
   "elogia la calma del lugar para quienes prefieren comer sin prisa",
   "describe de forma neutral el sistema de reservas del restaurante"],
  ["La oración dice lo contrario de lo que significa: presenta la espera como virtud para criticarla, como confirma «a mere forty minutes».",
   "Leerla como elogio ignora la ironía que sostiene «a mere forty minutes» y «plenty of opportunity to admire the décor».",
   "No es neutral: «will not disappoint» y el resto del párrafo cargan la frase de evaluación negativa."],
  ["Lectura literal de la ironía", "Neutralidad que el texto no tiene"],
  "**La regla.** La ironía verbal expresa una evaluación opuesta al sentido literal; se reconoce por la incongruencia con los hechos narrados y por marcas como «a mere», «plenty of opportunity» o elogios desproporcionados. **Interpretación.** El MCER ubica en B2 y C1 la capacidad de captar actitudes y significados implícitos en textos de opinión. **En este caso.** Una mesa reservada con tres semanas de antelación estuvo lista 40 minutos tarde; presentarlo como algo que «no decepcionará» a quien disfruta esperar es una crítica irónica. **Las trampas.** El elogio de la calma toma la frase al pie de la letra; la descripción neutral ignora su carga evaluativa. Que el grupo luego escriba reseñas de restaurantes de Pasto es dato de relleno.",
  "Si el «elogio» choca con los hechos que siguen, es ironía.",
  3, MCER20 + " (C1: captar actitudes y significados implícitos); análisis del texto")

q(5, "Comprensión de lectura: valoración global de una reseña", "ENB-valoracion",
  "Which statement best summarises the reviewer's overall judgement of The Copper Pan, taking the whole review into account?",
  ["Excellent food is let down by poor timing, but it is worth returning",
   "The charming staff cannot make up for food that was disappointing",
   "The long wait spoiled the evening, so the reviewer will not return"],
  ["Recoge las dos caras: comida «genuinely excellent» y servicio lento, más la decisión explícita «I will go back».",
   "Invierte la valoración: el personal es encantador y la comida, lejos de decepcionar, es excelente.",
   "Contradice «I will go back»: la espera molesta al autor, pero no le impide volver."],
  ["Valoración invertida", "Conclusión contraria al texto"],
  "**La regla.** La valoración global de una reseña integra los aspectos positivos y negativos y la recomendación final; no basta con el tono del comienzo. **Interpretación.** Conectores como «To be fair» señalan el paso de la crítica al reconocimiento de lo positivo. **En este caso.** El autor critica la espera, reconoce con «To be fair» que la comida era excelente y el personal encantador, y declara que volverá, con una precaución. **Las trampas.** Una opción invierte los papeles de comida y personal; otra exagera el peso de la espera hasta negar el regreso que el texto afirma. El tema de los restaurantes de la plaza de Pasto no interviene.",
  "«To be fair» marca el giro: la valoración global suma lo que viene antes y después.",
  3, MCER20 + " (Leer para informarse y argumentar); análisis del texto")

q(5, "Pragmática: implicatura", "ENB-implicatura",
  "¿Qué implica el autor con la oración final «I will go back – but I will eat a sandwich before I leave home»?",
  ["que espera volver a esperar mucho antes de que le sirvan la comida",
   "que las porciones del restaurante le parecieron demasiado pequeñas",
   "que prefiere la comida casera a la que se sirve en el restaurante"],
  ["La implicatura se apoya en el tema dominante de la reseña, la demora: comer antes de salir es la precaución contra otra larga espera.",
   "El texto no menciona el tamaño de las porciones; esa lectura no se conecta con ningún dato de la reseña.",
   "Contradice el elogio de la comida («genuinely excellent») y la decisión de volver al restaurante."],
  ["Inferencia sin apoyo textual", "Contradicción con la valoración"],
  "**La regla.** Una implicatura conversacional (Grice, 1975) es lo que el hablante comunica sin decirlo, inferido a partir de lo dicho y del contexto; para ser válida debe ser la interpretación más relevante dada la información disponible. **Interpretación.** El contexto relevante de un cierre suele ser el tema central del texto. **En este caso.** Toda la reseña gira en torno a la demora; anunciar un sándwich antes de salir implica, con humor, que espera volver a esperar mucho. **Las trampas.** Las porciones pequeñas son una inferencia posible en abstracto, pero el texto no ofrece ningún indicio; la preferencia por la comida casera contradice el elogio explícito. El número de estudiantes del grupo de Óscar es dato de relleno.",
  "Una implicatura se ancla en el tema del texto, no en lo que podría pasar en cualquier restaurante.",
  3, "Grice (1975), Logic and Conversation (implicatura conversacional)")

# ---------- T6 tareas escolares
q(6, "Conectores: concesión y contraargumento", "ENB-conectores",
  "¿Qué función cumple «Admittedly» al comienzo de la segunda oración, teniendo en cuenta la postura que defiende el autor?",
  ["conceder un argumento contrario antes de refutarlo con «Nevertheless»",
   "introducir la conclusión principal que el autor defiende en el texto",
   "añadir un argumento más en contra de las tareas para los niños pequeños"],
  ["«Admittedly» reconoce beneficios de las tareas (rutinas, información a los padres) que el autor matiza enseguida con «Nevertheless».",
   "La conclusión llega al final con «Consequently»; «Admittedly» introduce una concesión, no la tesis.",
   "Lo que introduce son argumentos a favor de las tareas, es decir, contrarios a la postura del autor."],
  ["Conector confundido con conclusión", "Función invertida"],
  "**La regla.** Los conectores concesivos (admittedly, granted, it is true that) reconocen un argumento contrario a la tesis; suelen ir seguidos de un conector adversativo (nevertheless, however) que restablece la postura del autor. **Interpretación.** La pareja concesión-adversación es una estrategia argumentativa: el autor se muestra justo antes de contraargumentar. **En este caso.** «Admittedly» presenta dos ventajas de las tareas; «Nevertheless» introduce la evidencia de una relación débil con el rendimiento y los costos observables. **Las trampas.** Confundir la concesión con la conclusión ignora que esta llega con «Consequently»; tomarla como argumento en contra invierte su función. La duración de la sesión virtual es dato de relleno.",
  "«Admittedly…, nevertheless…»: primero concedo, después refuto.",
  3, "Halliday y Hasan (1976), conjunción adversativa y concesiva; " + MCER20 + " (B2: reconocer estructuras del texto discursivo)")

q(6, "Organización del texto argumentativo", "ENB-organizacion",
  "¿Cuál de estas secuencias describe mejor la organización del párrafo que el tutor pide analizar a Hernán?",
  ["tesis polémica, concesión, contraargumento, matiz y recomendación",
   "problema, causas, consecuencias y solución en orden cronológico",
   "comparación de dos políticas, ventajas de cada una y conclusión neutral"],
  ["Sigue el texto: afirmación polémica inicial, concesión («Admittedly»), contraargumento («Nevertheless»), matiz («It is not that… rather») y propuesta («Consequently»).",
   "No hay causas ni secuencia temporal; las consecuencias que aparecen (conflicto, fatiga) son costos dentro del contraargumento.",
   "No compara dos políticas ni concluye de forma neutral: el autor toma partido y recomienda una política concreta."],
  ["Esquema textual de otro género", "Neutralidad inexistente"],
  "**La regla.** La organización de un texto se reconstruye siguiendo los conectores y la función de cada oración; el MCER sitúa en B2 la capacidad de reconocer estructuras como argumentos contrastados o problema-solución. **Interpretación.** Cada conector marca un movimiento retórico: concesión, adversación, rectificación, consecuencia. **En este caso.** El párrafo abre con una afirmación polémica, concede ventajas, las contrarresta con evidencia, matiza que el valor depende de la edad y termina en una recomendación. **Las trampas.** El esquema problema-causas-solución se parece por el cierre propositivo, pero no hay causas ni cronología; la comparación neutral ignora que el autor toma partido. La política de tareas del colegio de Zipaquirá es dato de relleno.",
  "Siga los conectores como señales de tránsito: cada uno marca un movimiento del argumento.",
  3, MCER20 + " (B2: reconocer estructuras del texto discursivo)")

q(6, "Inferencia: postura del autor", "ENB-postura",
  "Which of these statements would the writer of the paragraph most probably agree with, according to the argument presented?",
  ["Regular homework may be useful for fifteen-year-olds",
   "Homework should be abolished in primary schools",
   "Homework rarely causes problems in family life"],
  ["El autor reserva las tareas regulares y sustanciales para adolescentes, «for whom the benefits are clearer».",
   "El autor no propone abolirlas: pide tareas cortas y opcionales para los más pequeños y aclara que no carecen de valor.",
   "Contradice el texto, que menciona el conflicto familiar entre los costos fáciles de observar."],
  ["Conclusión extrema que el texto matiza", "Contradicción con el texto"],
  "**La regla.** Para inferir con qué estaría de acuerdo un autor hay que aplicar su argumento a un caso nuevo sin ir más allá de lo que defiende: ni más fuerte ni contrario. **Interpretación.** Las rectificaciones («It is not that… rather…») delimitan con precisión el alcance de la postura. **En este caso.** El autor afirma que el valor de las tareas depende de la edad y recomienda tareas regulares para adolescentes; un estudiante de quince años entra en ese grupo. **Las trampas.** La abolición en primaria parece coherente con el tono crítico, pero el autor la descarta al pedir tareas cortas y opcionales; la ausencia de problemas familiares contradice los costos que menciona. El curso virtual de Hernán es contexto de relleno.",
  "No haga al autor más radical de lo que es: lea las rectificaciones «It is not that… rather».",
  3, MCER20 + " (B2: comprender artículos con postura); análisis del texto")
