# Registro de cambios de las 3.000 preguntas generales

Fecha: 16 de diciembre de 2026. Fuente: «Banco de preguntas general» del archivo Banco_preguntas_Doces.json. Scripts: `verifica.py` (recálculo numérico) y `rev.py` (revisión). Se conservan todos los ids y campos originales; cada pregunta trae el campo nuevo `rev` con los cambios que recibió, `familia` (plantilla normalizada), `dificultad_original` y, cuando aplica, `casi_duplicado_de`.

## Resumen

| Componente | Preguntas | Correcciones numéricas | Distractores eliminados | Opciones repetidas reescritas | Arreglos de gramática | Rellenos quitados | Dificultad antes (1/2/3) | Dificultad ahora (1/2/3) | Familias | Correcta más larga antes → ahora |
|---|---|---|---|---|---|---|---|---|---|---|
| Conocimientos pedagógicos | 500 | 0 | 500 | 0 | 0 | 387 | 16/134/350 | 0/375/125 | 60 | 19 % → 27 % |
| Prueba psicotécnica | 500 | 0 | 500 | 0 | 0 | 387 | 17/133/350 | 0/375/125 | 60 | 23 % → 23 % |
| Lectura crítica | 500 | 0 | 500 | 250 | 895 | 0 | 25/125/350 | 0/375/125 | 20 | 34 % → 26 % |
| Razonamiento cuantitativo | 500 | 0 | 500 | 0 | 0 | 0 | 25/125/350 | 125/225/150 | 20 | 2 % → 3 % |
| Matemáticas | 500 | 0 | 500 | 0 | 12 | 0 | 25/125/350 | 100/225/175 | 20 | 4 % → 6 % |
| Ciencias Naturales y Educación Ambiental | 500 | 0 | 500 | 300 | 4 | 0 | 25/125/350 | 175/200/125 | 20 | 4 % → 12 % |

Total ahora: 400 de dificultad 1, 1775 de dificultad 2 y 825 de dificultad 3 (antes 133, 767 y 2.100). En las numéricas la «correcta más larga» no es una pista porque las opciones son cifras.

## 1. Verificación numérica

Se recalcularon con Python las 1.300 preguntas numéricas (13 plantillas de situación × 4 preguntas): funciones afines (200, Matemáticas y Razonamiento cuantitativo), franja en un rectángulo (200), probabilidad con fichas (100), crecimiento por duplicación (200), modelos cuadráticos (100), proporcionalidad y reserva (100), tasas en dos grupos (200, Razonamiento cuantitativo y Ciencias), diluciones (100) y fuerza, trabajo y energía (100). Los parámetros se leen de la situación con expresiones regulares y la respuesta se compara con la clave con tolerancia de redondeo a tres decimales.

- Claves correctas: **1.300 de 1.300**. No hubo que corregir ninguna clave ni cifra.
- Ningún distractor coincide con el valor correcto.
- Redondeo: las cifras se presentan con hasta tres decimales y sin ceros finales (por ejemplo «68,28 %»), de forma uniforme en todo el banco; se dejó así.
- En las 200 preguntas de diseño experimental de Ciencias se comprobó además que la opción correcta cuenta bien las unidades experimentales (montajes) y la diferencia de medias, y que el distractor de seudorréplicas multiplica montajes por lecturas.

## 2. Paso a tres opciones (A, B, C)

Los simulacros de referencia y la guía de orientación de 2022 usan tres opciones. Se quitó un distractor por pregunta y se reasignaron las letras con una semilla fija, de modo que la clave quedó repartida casi por tercios (A/B/C) en cada componente. Se actualizaron `explicaciones_por_opcion`, `tipo_por_opcion`, `respuesta_correcta` y `texto_respuesta`.

| Componente | Distractor eliminado (tipo original) |
|---|---|
| Conocimientos pedagógicos | Doble sustitución: 500 |
| Prueba psicotécnica | Doble sustitución: 500 |
| Lectura crítica | Inversión: 125, Supuesto indebido: 250, Criterio parcial: 125 |
| Razonamiento cuantitativo | Dato omitido: 236, Base incorrecta: 86, Modelo equivocado: 178 |
| Matemáticas | Dato omitido: 150, Modelo equivocado: 215, Base incorrecta: 135 |
| Ciencias Naturales y Educación Ambiental | Cambio de objetivo: 100, Criterio parcial: 50, Supuesto indebido: 50, Modelo equivocado: 127, Base incorrecta: 75, Dato omitido: 98 |

Criterios: en Conocimientos pedagógicos y Prueba psicotécnica sale siempre la «doble sustitución» (acción e indicador equivocados a la vez, la más fácil de descartar). En las numéricas sale el valor más alejado del correcto. En Lectura crítica salen la inversión (pregunta 1), los dos distractores constantes que se repetían en 125 preguntas cada uno («una cronología de reuniones…» y «sustituir el objetivo del proyecto…») y la réplica de la «segunda firma» (pregunta 4). En Ciencias salen «usar el número de lecturas…», «los promedios bastan…», «conservar solo dos combinaciones…» y el distractor de doble error de la pregunta de precisión.

## 3. Opciones repetidas reescritas con los datos de cada caso

- Lectura crítica: los otros dos distractores constantes («otra copia de las cifras globales…» y «corregir un error de cálculo…», 125 veces cada uno) se cambiaron por cuatro redacciones que usan el programa y el resultado del caso; siguen siendo incorrectos porque el comité ya aceptó que las cifras son exactas.
- Ciencias (diseño experimental): las opciones que se repetían 25 o 50 veces se reescribieron con el factor, la respuesta, la variable confusora y la diferencia de medias de cada caso; en la pregunta del diseño factorial se reescribieron las tres opciones para que la correcta no sea siempre la más larga.

Ejemplos (antes → después):

- l001-2: «otra copia de las cifras globales revisada por la coordinación» → «otra revisión de las cifras globales sobre la comprensión de cuentos hecha por la coordinación»
- l001-3: «corregir un error de cálculo en los datos de la columna» → «ajustar el tamaño del grupo que se reporta en la columna»
- l002-2: «otra copia de las cifras globales revisada por la coordinación» → «otra revisión de las cifras globales sobre la comprensión de cuentos hecha por la coordinación»
- l002-3: «corregir un error de cálculo en los datos de la columna» → «desmentir la exactitud de los datos que cita la columna»
- l003-2: «otra copia de las cifras globales revisada por la coordinación» → «la firma del coordinador que avale las cifras publicadas sobre la lectura en parejas»
- l003-3: «corregir un error de cálculo en los datos de la columna» → «ajustar el tamaño del grupo que se reporta en la columna»
- l004-2: «otra copia de las cifras globales revisada por la coordinación» → «la confirmación de que los datos sobre la comprensión de cuentos se transcribieron sin errores»
- l004-3: «corregir un error de cálculo en los datos de la columna» → «corregir un error de cálculo en los datos sobre la comprensión de cuentos»
- l005-2: «otra copia de las cifras globales revisada por la coordinación» → «la firma del coordinador que avale las cifras publicadas sobre la lectura en parejas»
- l005-3: «corregir un error de cálculo en los datos de la columna» → «rectificar una cifra mal transcrita en la columna sobre la lectura en parejas»

## 4. Gramática y rellenos

- «de el» → «del» y «a el» → «al» (enunciados, opciones y explicaciones), «cada 1 días» → «cada día», mayúscula después de punto (375 explicaciones y 250 justificaciones de Lectura crítica decían «… decisivo. la secuencia…»).
- Se quitaron rellenos que solo alargaban opciones al azar: «de forma explícita», «de forma específica» y «, por otra parte,» (774 opciones en Conocimientos pedagógicos y Prueba psicotécnica).
- En 242 preguntas de esos dos componentes las tres opciones terminaban con la misma frase («… al documentar una auditoría de residuos»); se quitó de las opciones porque el contexto ya está en la situación.

- l001-1 justificacion: «La conclusión conserva el matiz decisivo. la secuencia temporal no aísla efectos simultáneos.» → «La conclusión conserva el matiz decisivo. La secuencia temporal no aísla efectos simultáneos.»
- l001-1 exA: «La conclusión conserva el matiz decisivo. la secuencia temporal no aísla efectos simultáneos.» → «La conclusión conserva el matiz decisivo. La secuencia temporal no aísla efectos simultáneos.»
- l001-1 exB: «La reserva del texto no prueba la afirmación contraria. la secuencia temporal no aísla efectos simultáneos.» → «La reserva del texto no prueba la afirmación contraria. La secuencia temporal no aísla efectos simultáneos.»

## 5. Dificultad honesta por familia

Criterio: 1 = una operación o lectura directa; 2 = aplicar una regla con un distractor fuerte; 3 = solo si cumple dos condiciones (encadenar pasos con cambio de base o de condición, condicional, excepción, separar el dato de relleno o elegir la más ajustada entre opciones válidas). Antes el 70 % estaba marcado como dificultad 3, incluidos porcentajes de un paso.

| Componente | Familia | Preguntas | Dificultad antes → ahora |
|---|---|---|---|
| Conocimientos pedagógicos | PED · Atribución individual · decisión ante el problema inmediato | 9 | 2: 9 → 2 |
| Conocimientos pedagógicos | PED · Atribución individual · evidencias para comprobar | 9 | 3: 9 → 2 |
| Conocimientos pedagógicos | PED · Atribución individual · reparo a una conclusión | 9 | 3: 9 → 2 |
| Conocimientos pedagógicos | PED · Atribución individual · criterio pendiente | 9 | 3: 9 → 3 |
| Conocimientos pedagógicos | PED · Transferencia autónoma · decisión ante el problema inmediato | 9 | 2: 9 → 2 |
| Conocimientos pedagógicos | PED · Transferencia autónoma · evidencias para comprobar | 9 | 3: 9 → 2 |
| Conocimientos pedagógicos | PED · Transferencia autónoma · reparo a una conclusión | 9 | 3: 9 → 2 |
| Conocimientos pedagógicos | PED · Transferencia autónoma · criterio pendiente | 9 | 3: 9 → 3 |
| Conocimientos pedagógicos | PED · Diferenciación pedagógica · decisión ante el problema inmediato | 9 | 2: 9 → 2 |
| Conocimientos pedagógicos | PED · Diferenciación pedagógica · evidencias para comprobar | 9 | 3: 9 → 2 |
| Conocimientos pedagógicos | PED · Diferenciación pedagógica · reparo a una conclusión | 9 | 3: 9 → 2 |
| Conocimientos pedagógicos | PED · Diferenciación pedagógica · criterio pendiente | 9 | 3: 9 → 3 |
| Conocimientos pedagógicos | PED · Coevaluación formativa · decisión ante el problema inmediato | 9 | 2: 9 → 2 |
| Conocimientos pedagógicos | PED · Coevaluación formativa · evidencias para comprobar | 9 | 3: 9 → 2 |
| Conocimientos pedagógicos | PED · Coevaluación formativa · reparo a una conclusión | 9 | 3: 9 → 2 |
| Conocimientos pedagógicos | PED · Coevaluación formativa · criterio pendiente | 9 | 3: 9 → 3 |
| Conocimientos pedagógicos | PED · Comunicación institucional · decisión ante el problema inmediato | 9 | 2: 9 → 2 |
| Conocimientos pedagógicos | PED · Comunicación institucional · evidencias para comprobar | 9 | 2: 9 → 2 |
| Conocimientos pedagógicos | PED · Comunicación institucional · reparo a una conclusión | 9 | 3: 9 → 2 |
| Conocimientos pedagógicos | PED · Comunicación institucional · criterio pendiente | 9 | 3: 9 → 3 |
| Conocimientos pedagógicos | PED · Regulación del aprendizaje · decisión ante el problema inmediato | 8 | 2: 8 → 2 |
| Conocimientos pedagógicos | PED · Regulación del aprendizaje · evidencias para comprobar | 8 | 3: 8 → 2 |
| Conocimientos pedagógicos | PED · Regulación del aprendizaje · reparo a una conclusión | 8 | 3: 8 → 2 |
| Conocimientos pedagógicos | PED · Regulación del aprendizaje · criterio pendiente | 8 | 3: 8 → 3 |
| Conocimientos pedagógicos | PED · Diagnóstico de saberes previos · decisión ante el problema inmediato | 8 | 1: 8 → 2 |
| Conocimientos pedagógicos | PED · Diagnóstico de saberes previos · evidencias para comprobar | 8 | 2: 8 → 2 |
| Conocimientos pedagógicos | PED · Diagnóstico de saberes previos · reparo a una conclusión | 8 | 3: 8 → 2 |
| Conocimientos pedagógicos | PED · Diagnóstico de saberes previos · criterio pendiente | 8 | 3: 8 → 3 |
| Conocimientos pedagógicos | PED · Cambio conceptual · decisión ante el problema inmediato | 8 | 2: 8 → 2 |
| Conocimientos pedagógicos | PED · Cambio conceptual · evidencias para comprobar | 8 | 3: 8 → 2 |
| Conocimientos pedagógicos | PED · Cambio conceptual · reparo a una conclusión | 8 | 3: 8 → 2 |
| Conocimientos pedagógicos | PED · Cambio conceptual · criterio pendiente | 8 | 3: 8 → 3 |
| Conocimientos pedagógicos | PED · Seguimiento de procesos · decisión ante el problema inmediato | 8 | 2: 8 → 2 |
| Conocimientos pedagógicos | PED · Seguimiento de procesos · evidencias para comprobar | 8 | 3: 8 → 2 |
| Conocimientos pedagógicos | PED · Seguimiento de procesos · reparo a una conclusión | 8 | 3: 8 → 2 |
| Conocimientos pedagógicos | PED · Seguimiento de procesos · criterio pendiente | 8 | 3: 8 → 3 |
| Conocimientos pedagógicos | PED · Coherencia con el SIEE · decisión ante el problema inmediato | 8 | 2: 8 → 2 |
| Conocimientos pedagógicos | PED · Coherencia con el SIEE · evidencias para comprobar | 8 | 3: 8 → 2 |
| Conocimientos pedagógicos | PED · Coherencia con el SIEE · reparo a una conclusión | 8 | 3: 8 → 2 |
| Conocimientos pedagógicos | PED · Coherencia con el SIEE · criterio pendiente | 8 | 3: 8 → 3 |
| Conocimientos pedagógicos | PED · Acceso al material · decisión ante el problema inmediato | 8 | 2: 8 → 2 |
| Conocimientos pedagógicos | PED · Acceso al material · evidencias para comprobar | 8 | 2: 8 → 2 |
| Conocimientos pedagógicos | PED · Acceso al material · reparo a una conclusión | 8 | 3: 8 → 2 |
| Conocimientos pedagógicos | PED · Acceso al material · criterio pendiente | 8 | 3: 8 → 3 |
| Conocimientos pedagógicos | PED · Consistencia entre evaluadores · decisión ante el problema inmediato | 8 | 2: 8 → 2 |
| Conocimientos pedagógicos | PED · Consistencia entre evaluadores · evidencias para comprobar | 8 | 3: 8 → 2 |
| Conocimientos pedagógicos | PED · Consistencia entre evaluadores · reparo a una conclusión | 8 | 3: 8 → 2 |
| Conocimientos pedagógicos | PED · Consistencia entre evaluadores · criterio pendiente | 8 | 3: 8 → 3 |
| Conocimientos pedagógicos | PED · Flexibilidad de la evaluación · decisión ante el problema inmediato | 8 | 2: 8 → 2 |
| Conocimientos pedagógicos | PED · Flexibilidad de la evaluación · evidencias para comprobar | 8 | 3: 8 → 2 |
| Conocimientos pedagógicos | PED · Flexibilidad de la evaluación · reparo a una conclusión | 8 | 3: 8 → 2 |
| Conocimientos pedagógicos | PED · Flexibilidad de la evaluación · criterio pendiente | 8 | 3: 8 → 3 |
| Conocimientos pedagógicos | PED · Uso de recursos · decisión ante el problema inmediato | 8 | 1: 8 → 2 |
| Conocimientos pedagógicos | PED · Uso de recursos · evidencias para comprobar | 8 | 3: 8 → 2 |
| Conocimientos pedagógicos | PED · Uso de recursos · reparo a una conclusión | 8 | 3: 8 → 2 |
| Conocimientos pedagógicos | PED · Uso de recursos · criterio pendiente | 8 | 3: 8 → 3 |
| Conocimientos pedagógicos | PED · Convivencia escolar · decisión ante el problema inmediato | 8 | 2: 8 → 2 |
| Conocimientos pedagógicos | PED · Convivencia escolar · evidencias para comprobar | 8 | 3: 8 → 2 |
| Conocimientos pedagógicos | PED · Convivencia escolar · reparo a una conclusión | 8 | 3: 8 → 2 |
| Conocimientos pedagógicos | PED · Convivencia escolar · criterio pendiente | 8 | 3: 8 → 3 |
| Prueba psicotécnica | PSI · Confidencialidad · decisión ante el problema inmediato | 9 | 2: 9 → 2 |
| Prueba psicotécnica | PSI · Confidencialidad · evidencias para comprobar | 9 | 3: 9 → 2 |
| Prueba psicotécnica | PSI · Confidencialidad · reparo a una conclusión | 9 | 3: 9 → 2 |
| Prueba psicotécnica | PSI · Confidencialidad · criterio pendiente | 9 | 3: 9 → 3 |
| Prueba psicotécnica | PSI · Desarrollo de autonomía · decisión ante el problema inmediato | 9 | 2: 9 → 2 |
| Prueba psicotécnica | PSI · Desarrollo de autonomía · evidencias para comprobar | 9 | 3: 9 → 2 |
| Prueba psicotécnica | PSI · Desarrollo de autonomía · reparo a una conclusión | 9 | 3: 9 → 2 |
| Prueba psicotécnica | PSI · Desarrollo de autonomía · criterio pendiente | 9 | 3: 9 → 3 |
| Prueba psicotécnica | PSI · Integridad profesional · decisión ante el problema inmediato | 9 | 2: 9 → 2 |
| Prueba psicotécnica | PSI · Integridad profesional · evidencias para comprobar | 9 | 3: 9 → 2 |
| Prueba psicotécnica | PSI · Integridad profesional · reparo a una conclusión | 9 | 3: 9 → 2 |
| Prueba psicotécnica | PSI · Integridad profesional · criterio pendiente | 9 | 3: 9 → 3 |
| Prueba psicotécnica | PSI · Comunicación asertiva · decisión ante el problema inmediato | 9 | 2: 9 → 2 |
| Prueba psicotécnica | PSI · Comunicación asertiva · evidencias para comprobar | 9 | 3: 9 → 2 |
| Prueba psicotécnica | PSI · Comunicación asertiva · reparo a una conclusión | 9 | 3: 9 → 2 |
| Prueba psicotécnica | PSI · Comunicación asertiva · criterio pendiente | 9 | 3: 9 → 3 |
| Prueba psicotécnica | PSI · Diligencia · decisión ante el problema inmediato | 9 | 1: 9 → 2 |
| Prueba psicotécnica | PSI · Diligencia · evidencias para comprobar | 9 | 2: 9 → 2 |
| Prueba psicotécnica | PSI · Diligencia · reparo a una conclusión | 9 | 3: 9 → 2 |
| Prueba psicotécnica | PSI · Diligencia · criterio pendiente | 9 | 3: 9 → 3 |
| Prueba psicotécnica | PSI · Responsabilidad por el error · decisión ante el problema inmediato | 8 | 2: 8 → 2 |
| Prueba psicotécnica | PSI · Responsabilidad por el error · evidencias para comprobar | 8 | 3: 8 → 2 |
| Prueba psicotécnica | PSI · Responsabilidad por el error · reparo a una conclusión | 8 | 3: 8 → 2 |
| Prueba psicotécnica | PSI · Responsabilidad por el error · criterio pendiente | 8 | 3: 8 → 3 |
| Prueba psicotécnica | PSI · Escucha activa · decisión ante el problema inmediato | 8 | 2: 8 → 2 |
| Prueba psicotécnica | PSI · Escucha activa · evidencias para comprobar | 8 | 2: 8 → 2 |
| Prueba psicotécnica | PSI · Escucha activa · reparo a una conclusión | 8 | 3: 8 → 2 |
| Prueba psicotécnica | PSI · Escucha activa · criterio pendiente | 8 | 3: 8 → 3 |
| Prueba psicotécnica | PSI · Corresponsabilidad · decisión ante el problema inmediato | 8 | 2: 8 → 2 |
| Prueba psicotécnica | PSI · Corresponsabilidad · evidencias para comprobar | 8 | 3: 8 → 2 |
| Prueba psicotécnica | PSI · Corresponsabilidad · reparo a una conclusión | 8 | 3: 8 → 2 |
| Prueba psicotécnica | PSI · Corresponsabilidad · criterio pendiente | 8 | 3: 8 → 3 |
| Prueba psicotécnica | PSI · Iniciativa · decisión ante el problema inmediato | 8 | 2: 8 → 2 |
| Prueba psicotécnica | PSI · Iniciativa · evidencias para comprobar | 8 | 3: 8 → 2 |
| Prueba psicotécnica | PSI · Iniciativa · reparo a una conclusión | 8 | 3: 8 → 2 |
| Prueba psicotécnica | PSI · Iniciativa · criterio pendiente | 8 | 3: 8 → 3 |
| Prueba psicotécnica | PSI · Compromiso institucional · decisión ante el problema inmediato | 8 | 2: 8 → 2 |
| Prueba psicotécnica | PSI · Compromiso institucional · evidencias para comprobar | 8 | 3: 8 → 2 |
| Prueba psicotécnica | PSI · Compromiso institucional · reparo a una conclusión | 8 | 3: 8 → 2 |
| Prueba psicotécnica | PSI · Compromiso institucional · criterio pendiente | 8 | 3: 8 → 3 |
| Prueba psicotécnica | PSI · Negociación colaborativa · decisión ante el problema inmediato | 8 | 2: 8 → 2 |
| Prueba psicotécnica | PSI · Negociación colaborativa · evidencias para comprobar | 8 | 3: 8 → 2 |
| Prueba psicotécnica | PSI · Negociación colaborativa · reparo a una conclusión | 8 | 3: 8 → 2 |
| Prueba psicotécnica | PSI · Negociación colaborativa · criterio pendiente | 8 | 3: 8 → 3 |
| Prueba psicotécnica | PSI · Participación oportuna · decisión ante el problema inmediato | 8 | 2: 8 → 2 |
| Prueba psicotécnica | PSI · Participación oportuna · evidencias para comprobar | 8 | 3: 8 → 2 |
| Prueba psicotécnica | PSI · Participación oportuna · reparo a una conclusión | 8 | 3: 8 → 2 |
| Prueba psicotécnica | PSI · Participación oportuna · criterio pendiente | 8 | 3: 8 → 3 |
| Prueba psicotécnica | PSI · Manejo de diferencias · decisión ante el problema inmediato | 8 | 2: 8 → 2 |
| Prueba psicotécnica | PSI · Manejo de diferencias · evidencias para comprobar | 8 | 3: 8 → 2 |
| Prueba psicotécnica | PSI · Manejo de diferencias · reparo a una conclusión | 8 | 3: 8 → 2 |
| Prueba psicotécnica | PSI · Manejo de diferencias · criterio pendiente | 8 | 3: 8 → 3 |
| Prueba psicotécnica | PSI · Imparcialidad · decisión ante el problema inmediato | 8 | 2: 8 → 2 |
| Prueba psicotécnica | PSI · Imparcialidad · evidencias para comprobar | 8 | 3: 8 → 2 |
| Prueba psicotécnica | PSI · Imparcialidad · reparo a una conclusión | 8 | 3: 8 → 2 |
| Prueba psicotécnica | PSI · Imparcialidad · criterio pendiente | 8 | 3: 8 → 3 |
| Prueba psicotécnica | PSI · Respeto · decisión ante el problema inmediato | 8 | 1: 8 → 2 |
| Prueba psicotécnica | PSI · Respeto · evidencias para comprobar | 8 | 2: 8 → 2 |
| Prueba psicotécnica | PSI · Respeto · reparo a una conclusión | 8 | 3: 8 → 2 |
| Prueba psicotécnica | PSI · Respeto · criterio pendiente | 8 | 3: 8 → 3 |
| Lectura crítica | LC · Causalidad · conclusión que conserva el dato | 25 | 2: 25 → 2 |
| Lectura crítica | LC · Causalidad · dato que cubre el vacío | 25 | 3: 25 → 2 |
| Lectura crítica | LC · Causalidad · función de la precisión | 25 | 3: 25 → 2 |
| Lectura crítica | LC · Causalidad · réplica con verificación | 25 | 3: 25 → 3 |
| Lectura crítica | LC · Selección de la muestra · conclusión que conserva el dato | 25 | 1: 25 → 2 |
| Lectura crítica | LC · Selección de la muestra · dato que cubre el vacío | 25 | 3: 25 → 2 |
| Lectura crítica | LC · Selección de la muestra · función de la precisión | 25 | 3: 25 → 2 |
| Lectura crítica | LC · Selección de la muestra · réplica con verificación | 25 | 3: 25 → 3 |
| Lectura crítica | LC · Indicadores · conclusión que conserva el dato | 25 | 2: 25 → 2 |
| Lectura crítica | LC · Indicadores · dato que cubre el vacío | 25 | 2: 25 → 2 |
| Lectura crítica | LC · Indicadores · función de la precisión | 25 | 3: 25 → 2 |
| Lectura crítica | LC · Indicadores · réplica con verificación | 25 | 3: 25 → 3 |
| Lectura crítica | LC · Condiciones necesarias · conclusión que conserva el dato | 25 | 2: 25 → 2 |
| Lectura crítica | LC · Condiciones necesarias · dato que cubre el vacío | 25 | 3: 25 → 2 |
| Lectura crítica | LC · Condiciones necesarias · función de la precisión | 25 | 3: 25 → 2 |
| Lectura crítica | LC · Condiciones necesarias · réplica con verificación | 25 | 3: 25 → 3 |
| Lectura crítica | LC · Contraejemplos · conclusión que conserva el dato | 25 | 2: 25 → 2 |
| Lectura crítica | LC · Contraejemplos · dato que cubre el vacío | 25 | 3: 25 → 2 |
| Lectura crítica | LC · Contraejemplos · función de la precisión | 25 | 3: 25 → 2 |
| Lectura crítica | LC · Contraejemplos · réplica con verificación | 25 | 3: 25 → 3 |
| Razonamiento cuantitativo | Proporcionalidad y reserva · rendimiento unitario | 25 | 2: 25 → 1 |
| Razonamiento cuantitativo | Proporcionalidad y reserva · disponible tras la reserva | 25 | 3: 25 → 2 |
| Razonamiento cuantitativo | Proporcionalidad y reserva · entradas para una meta | 25 | 3: 25 → 2 |
| Razonamiento cuantitativo | Proporcionalidad y reserva · crecimiento y puntos porcentuales | 25 | 3: 25 → 3 |
| Razonamiento cuantitativo | Funciones afines · punto de cruce | 25 | 2: 25 → 2 |
| Razonamiento cuantitativo | Funciones afines · total en el cruce | 25 | 3: 25 → 2 |
| Razonamiento cuantitativo | Funciones afines · ahorro en un valor dado | 25 | 3: 25 → 2 |
| Razonamiento cuantitativo | Funciones afines · cruce con parámetros modificados | 25 | 3: 25 → 3 |
| Razonamiento cuantitativo | Tasas en dos grupos · tasa de un grupo | 25 | 1: 25 → 1 |
| Razonamiento cuantitativo | Tasas en dos grupos · tasa conjunta | 25 | 3: 25 → 2 |
| Razonamiento cuantitativo | Tasas en dos grupos · probabilidad condicionada al éxito | 25 | 3: 25 → 2 |
| Razonamiento cuantitativo | Tasas en dos grupos · tasa con datos agregados | 25 | 3: 25 → 2 |
| Razonamiento cuantitativo | Franja en un rectángulo · perímetro exterior | 25 | 2: 25 → 1 |
| Razonamiento cuantitativo | Franja en un rectángulo · área de la franja | 25 | 2: 25 → 2 |
| Razonamiento cuantitativo | Franja en un rectángulo · pérdida al ensanchar la franja | 25 | 3: 25 → 3 |
| Razonamiento cuantitativo | Franja en un rectángulo · área central a escala | 25 | 3: 25 → 3 |
| Razonamiento cuantitativo | Crecimiento por duplicación · término de la sucesión | 25 | 2: 25 → 1 |
| Razonamiento cuantitativo | Crecimiento por duplicación · retiro intermedio | 25 | 3: 25 → 3 |
| Razonamiento cuantitativo | Crecimiento por duplicación · promedio de lecturas | 25 | 3: 25 → 1 |
| Razonamiento cuantitativo | Crecimiento por duplicación · cambio del tiempo de duplicación | 25 | 3: 25 → 3 |
| Matemáticas | Funciones afines · punto de cruce | 25 | 2: 25 → 2 |
| Matemáticas | Funciones afines · total en el cruce | 25 | 2: 25 → 2 |
| Matemáticas | Funciones afines · ahorro en un valor dado | 25 | 3: 25 → 2 |
| Matemáticas | Funciones afines · cruce con parámetros modificados | 25 | 3: 25 → 3 |
| Matemáticas | Franja en un rectángulo · perímetro exterior | 25 | 2: 25 → 1 |
| Matemáticas | Franja en un rectángulo · área de la franja | 25 | 3: 25 → 2 |
| Matemáticas | Franja en un rectángulo · pérdida al ensanchar la franja | 25 | 3: 25 → 3 |
| Matemáticas | Franja en un rectángulo · área central a escala | 25 | 3: 25 → 3 |
| Matemáticas | Probabilidad con fichas · probabilidad simple | 25 | 1: 25 → 1 |
| Matemáticas | Probabilidad con fichas · dos colores sin reposición | 25 | 3: 25 → 2 |
| Matemáticas | Probabilidad con fichas · condicional «al menos una» | 25 | 3: 25 → 3 |
| Matemáticas | Probabilidad con fichas · exactamente una con reposición | 25 | 3: 25 → 2 |
| Matemáticas | Crecimiento por duplicación · término de la sucesión | 25 | 2: 25 → 1 |
| Matemáticas | Crecimiento por duplicación · retiro intermedio | 25 | 3: 25 → 3 |
| Matemáticas | Crecimiento por duplicación · promedio de lecturas | 25 | 3: 25 → 1 |
| Matemáticas | Crecimiento por duplicación · cambio del tiempo de duplicación | 25 | 3: 25 → 3 |
| Matemáticas | Modelos cuadráticos · ancho por ecuación cuadrática | 25 | 2: 25 → 2 |
| Matemáticas | Modelos cuadráticos · área de un sendero | 25 | 3: 25 → 2 |
| Matemáticas | Modelos cuadráticos · cuadrado de igual perímetro | 25 | 3: 25 → 3 |
| Matemáticas | Modelos cuadráticos · dimensiones transformadas | 25 | 3: 25 → 2 |
| Ciencias Naturales y Educación Ambiental | Indagación con variable confundida · variables de la gráfica | 25 | 1: 25 → 1 |
| Ciencias Naturales y Educación Ambiental | Indagación con variable confundida · alcance de la conclusión | 25 | 3: 25 → 3 |
| Ciencias Naturales y Educación Ambiental | Indagación con variable confundida · diseño factorial | 25 | 3: 25 → 2 |
| Ciencias Naturales y Educación Ambiental | Indagación con variable confundida · unidad experimental y réplicas | 25 | 3: 25 → 3 |
| Ciencias Naturales y Educación Ambiental | Diseño con asignación al azar · variables de la gráfica | 25 | 2: 25 → 1 |
| Ciencias Naturales y Educación Ambiental | Diseño con asignación al azar · alcance de la conclusión | 25 | 3: 25 → 3 |
| Ciencias Naturales y Educación Ambiental | Diseño con asignación al azar · diseño factorial | 25 | 3: 25 → 2 |
| Ciencias Naturales y Educación Ambiental | Diseño con asignación al azar · unidad experimental y réplicas | 25 | 3: 25 → 3 |
| Ciencias Naturales y Educación Ambiental | Diluciones y mezclas · masa de soluto | 25 | 2: 25 → 1 |
| Ciencias Naturales y Educación Ambiental | Diluciones y mezclas · dilución | 25 | 3: 25 → 1 |
| Ciencias Naturales y Educación Ambiental | Diluciones y mezclas · concentración por evaporación | 25 | 3: 25 → 2 |
| Ciencias Naturales y Educación Ambiental | Diluciones y mezclas · mezcla de soluciones | 25 | 3: 25 → 2 |
| Ciencias Naturales y Educación Ambiental | Fuerza, trabajo y energía · aceleración | 25 | 2: 25 → 1 |
| Ciencias Naturales y Educación Ambiental | Fuerza, trabajo y energía · fuerza neta | 25 | 2: 25 → 1 |
| Ciencias Naturales y Educación Ambiental | Fuerza, trabajo y energía · trabajo y energía cinética | 25 | 3: 25 → 2 |
| Ciencias Naturales y Educación Ambiental | Fuerza, trabajo y energía · trabajo para duplicar la rapidez | 25 | 3: 25 → 3 |
| Ciencias Naturales y Educación Ambiental | Tasas en dos grupos · tasa de un grupo | 25 | 2: 25 → 1 |
| Ciencias Naturales y Educación Ambiental | Tasas en dos grupos · tasa conjunta | 25 | 3: 25 → 2 |
| Ciencias Naturales y Educación Ambiental | Tasas en dos grupos · probabilidad condicionada al éxito | 25 | 3: 25 → 2 |
| Ciencias Naturales y Educación Ambiental | Tasas en dos grupos · tasa con datos agregados | 25 | 3: 25 → 2 |

## 6. Familias y casi duplicados

Cada pregunta tiene ahora `familia`. La app la usa para no poner dos preguntas de la misma familia en un simulacro mientras haya otras disponibles.

- Matemáticas y Razonamiento cuantitativo comparten tres plantillas idénticas: funciones afines (rectas que se cruzan), franja en un rectángulo y crecimiento por duplicación. Razonamiento cuantitativo y Ciencias comparten la de tasas en dos grupos (en Ciencias aparece como «Ecología y muestreo», pero es aritmética de porcentajes). La probabilidad con fichas es solo de Matemáticas. Por eso la familia es la misma en los dos componentes y el simulacro las trata como una sola.
- Casi duplicados: 381 preguntas repiten las mismas opciones y la misma familia que otra (cambia solo el contexto): Conocimientos pedagógicos: 110, Prueba psicotécnica: 103, Razonamiento cuantitativo: 39, Matemáticas: 109, Ciencias Naturales y Educación Ambiental: 20. Se marcaron con `casi_duplicado_de` y no se borraron. En Matemáticas y Razonamiento cuantitativo son rectángulos o rectas con los mismos números; en Conocimientos pedagógicos y Prueba psicotécnica, la pregunta 4 del mismo tema, que solo cambiaba en la frase final que se quitó.
- Duplicados exactos: ninguno.

## 7. Lo que no se cambió y conviene saber

- Las preguntas 1 y 4 de Lectura crítica siguen siendo plantillas: dentro de cada uno de los 5 temas, la opción correcta tiene el mismo texto en 25 situaciones. Con la familia, un simulacro no repite plantilla, pero en la práctica libre se reconocen pronto. Las preguntas nuevas de Lectura crítica (prefijo LC) traen textos propios.
- Las situaciones de Prueba psicotécnica mezclan un caso de convivencia laboral con un contexto de clase (por ejemplo, una auditoría de residuos); se dejaron como estaban.
- Las justificaciones de las generales son de una o dos frases; la app muestra además la regla, el recordatorio y la explicación de cada opción.
- No se citan normas en las generales, así que no hubo normas que verificar.
