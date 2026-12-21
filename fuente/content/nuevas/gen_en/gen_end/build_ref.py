import json
md = """### Qué es
La **Guía 22** del MEN (2006), *Estándares Básicos de Competencias en Lenguas Extranjeras: Inglés. Formar en lenguas extranjeras: ¡el reto!*, fija lo que los estudiantes deben saber y saber hacer en inglés al terminar cada grupo de grados, con niveles tomados del **MCER** (Consejo de Europa). Se publicó en el marco del Programa Nacional de Bilingüismo, cuya meta para 2019 era B1 para los egresados de la media, B2 para los docentes de inglés y C1 para los nuevos licenciados en idiomas. En 2016 el MEN entregó los **DBA de inglés** de 6.° a 11.° (programa Colombia Bilingüe) y publicó los de transición a 5.°; en 2018 presentó el **Currículo sugerido de inglés para transición y primaria**, como apoyo para llevar los DBA al aula. La **Ley 1651 de 2013** (Ley de bilingüismo) modificó los artículos 13, 20, 21, 22, 30 y 38 de la Ley 115.

### Lo más importante
| Grupo de grados | Nivel en Colombia | MCER |
|---|---|---|
| 1.° a 3.° | Principiante | A1 |
| 4.° y 5.° | Básico 1 | A2.1 |
| 6.° y 7.° | Básico 2 | A2.2 |
| 8.° y 9.° | Pre intermedio 1 | B1.1 |
| 10.° y 11.° | Pre intermedio 2 | B1.2 |

- **Cinco habilidades**: escucha, lectura, escritura, monólogos (hablar solo ante otros) y conversación (interactuar). Gramática y vocabulario no son habilidades: son parte de la competencia lingüística.
- **Tres competencias**: lingüística (léxico, fonología, sintaxis, ortografía), pragmática (uso funcional; incluye la discursiva, que organiza oraciones en secuencias, y la funcional) y sociolingüística (cortesía, registro, dialecto, acento). En la guía, los números 1, 2 y 3 al final de cada estándar indican la competencia que moviliza.
- Cada grupo tiene una descripción general del nivel y estándares específicos por habilidad. Los estándares **no son prerrequisitos** unos de otros: se desarrollan en espiral y de forma integrada.
- **DBA**: cada uno trae un enunciado («Al finalizar este grado, el/la estudiante…»), la habilidad, precisiones y un ejemplo. El ejemplo no es la única actividad; un DBA no es una clase; la numeración no indica orden; las actividades deben combinar varios DBA del grado. Los DBA no son por sí solos un currículo: se articulan con el PEI, el plan de área y el plan de aula.
- **MCER**: tres bandas, usuario básico (A1, A2), independiente (B1, B2) y competente (C1, C2). Se ubica a alguien en el nivel cuyos descriptores cumple y cuyo siguiente aún no alcanza. El Volumen complementario (2020) agregó pre A1 y escalas de mediación, interacción en línea y competencia plurilingüe.
- **Ley 1651**: básica primaria y secundaria deben desarrollar «habilidades de conversación, lectura y escritura al menos en una lengua extranjera»; el Gobierno da prelación al inglés en los colegios oficiales, «sin perjuicio» de la educación de los pueblos indígenas y tribales; el Estado solo contrata cursos de idiomas con oferentes certificados (art. 6). No fija horas semanales.
- **Saber 11 de inglés** (guía 2025-2): siete partes de selección de respuesta sobre léxico, avisos, conversaciones cortas, gramática y lectura; no evalúa producción oral ni escrita. Reporta niveles alineados con el MCER y uno inferior a A1. El nombre de ese nivel (A- o pre A1) y la existencia actual de B+ deben confirmarse en el reporte del año (verificar).

### Qué tener en cuenta en el examen
- Lea el grado: 7.° es A2.2, no A2.1; 9.° es B1.1; la meta B1 es de egreso, no de cada grado.
- Si el texto se entiende pero suena inadecuado para el interlocutor, es sociolingüística; si las oraciones son correctas pero no hacen texto, es pragmática (discursiva).
- El diagnóstico gradúa la ruta, pero no cambia el estándar del grado.
- El Currículo sugerido se adapta al contexto; no se aplica al pie de la letra.
- Prelación del inglés no es prohibición de otras lenguas ni exención para los pueblos indígenas.
- Un resultado de Saber 11 no informa sobre la oralidad del grupo.

> **Trampa típica:** confundir la meta de egreso (B1) o el nivel del libro de texto con el referente del grado, o leer la «prelación» del inglés de la Ley 1651 como exclusividad. Fíjese siempre en el grupo de grados y en la salvedad de la norma.
"""
ref = {
 "id": "ing",
 "t": "Inglés: Guía 22, DBA y currículo sugerido",
 "sh": "Guía 22 y DBA de inglés",
 "sub": "Estándares de inglés del MEN, DBA, Currículo sugerido, MCER, Ley 1651 y Saber 11 de inglés",
 "re": ["Guía 22", "Estándares Básicos de Competencias en Lenguas Extranjeras", "DBA de [Ii]nglés",
        "Derechos Básicos de Aprendizaje (DBA )?de [Ii]nglés", "[Cc]urrículo [Ss]ugerido", "MCER|Marco Común Europeo",
        "Ley 1651", "Programa Nacional de (Bilingüismo|Inglés)", "Colombia Very Well", "Colombia Bilingüe",
        "\\b(A2\\.[12]|B1\\.[12])\\b", "Saber 11[^.]{0,40}[Ii]nglés|[Ii]nglés[^.]{0,40}Saber 11"],
 "md": md,
 "fu": ["MEN, Guía 22: Estándares Básicos de Competencias en Lenguas Extranjeras: Inglés (mineducacion.gov.co)",
        "MEN, comunicado del 5 de febrero de 2016 sobre los DBA de inglés de 6.° a 11.° (mineducacion.gov.co)",
        "MEN, Derechos Básicos de Aprendizaje de Inglés, transición y primaria (colombiaaprende.edu.co)",
        "Colombia Aprende, colección «Derechos Básicos de Aprendizaje» (colombiaaprende.edu.co)",
        "MEN, comunicado del 3 de septiembre de 2018 sobre el Currículo sugerido de inglés para transición y primaria (mineducacion.gov.co)",
        "MEN, presentación del Programa Nacional de Inglés 2015-2025 «Colombia Very Well!» (mineducacion.gov.co)",
        "Ley 1651 de 2013 (funcionpublica.gov.co, Gestor Normativo)",
        "Icfes, Guía de orientación Saber 11.° 2025-2 y niveles de desempeño de la prueba de Inglés (icfes.gov.co)",
        "Consejo de Europa, MCER, Tabla 1 escala global y página del Volumen complementario (coe.int)"],
 "pend": ["Nombre actual del nivel inferior a A1 en el reporte de Saber 11 (A- o pre A1) y si se sigue reportando B+",
          "Ejes temáticos y módulos del Currículo sugerido de inglés de 6.° a 11.° (no se leyó el documento oficial)",
          "Estructura detallada de los DBA de 6.° a 11.° (se leyó el comunicado, no el documento)"]
}
n=len(md); print('md chars',n); assert 2500<=n<=5000
import re
for r in ref['re']: re.compile(r)
json.dump(ref,open('/home/user/nuevas_en/referente_en.json','w'),ensure_ascii=False,indent=1)
