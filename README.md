# OSYC · Concurso docente 2026

App de estudio sin internet para el concurso docente (Colombia), con tres modos que se eligen al entrar y se cambian desde el encabezado:

- **Ciencias Naturales y Educación Ambiental**
- **Matemáticas**
- **Idioma extranjero: Inglés**

Cada modo tiene su propio avance, estadísticas, repaso de errores, simulacros, sesión en pausa y copia de seguridad. Lo que se hace en un modo no aparece en los otros.

## Qué trae

- Componentes comunes en los tres modos: Conocimientos pedagógicos, Psicotécnica, Lectura crítica y Razonamiento cuantitativo.
- Componente disciplinar del modo (Ciencias, Matemáticas o Inglés). En Inglés no se muestran las 94 preguntas pedagógicas ambientadas en clases de ciencias o matemáticas.
- Preguntas de tres opciones (A, B, C) con justificación, por qué fallan las otras opciones, regla y familia de razonamiento.
- Niveles 1, 2 y 3 revisados por familia; se puede practicar o hacer simulacros solo de tercer nivel.
- Simulacro tipo examen: 140 preguntas en 300 minutos (48 pedagógicas, 26 psicotécnicas, 12 de lectura crítica, 12 de razonamiento cuantitativo, 42 disciplinares), una por familia, con prioridad al tercer nivel. Es una referencia de práctica, no la estructura oficial de 2026.
- Simulacros a la medida desde 5 preguntas, con mezcla de niveles, tiempo y retroalimentación inmediata opcional.
- Pausar y retomar, repaso por simulacro, repaso espaciado, modo oscuro, exportar e importar el avance.
- **Referentes para repasar** (Inicio y Más): diez lecturas cortas en palabras propias sobre la Guía 31 (evaluación anual de desempeño), la Guía 34 (mejoramiento institucional), la Guía 49 y la convivencia escolar (Ley 1620 y Decreto 1965 de 2013), la Guía 59 (gestión del riesgo), los Estándares Básicos de Competencias, los DBA, el PEI, el SIEE (Decreto 1290 de 2009), el DUA y el PIAR (Decreto 1421 de 2017). Cada una dice qué es, lo más importante y qué tener en cuenta en el examen, con las fuentes leídas; lo que no se pudo confirmar aparece marcado «verificar». Hay 33 casos de tercer nivel sobre su aplicación (en los tres modos), y las explicaciones que citan un referente traen el botón para abrir su lectura sin salir de la pregunta.
- Pantalla «Sobre el concurso» con la referencia de 2022 y la indicación de verificar todo en cnsc.gov.co.

## Banco personal de simulacros

El banco especializado comercial **no está en este repositorio**. Quien lo tenga puede cargarlo desde *Practicar* o *Más → Cargar mi banco de simulacros (JSON personal)*. Se guarda solo en el dispositivo (IndexedDB), con sus imágenes, y no se modifica. Los simulacros 14c, 13c y 8c aparecen en Ciencias; 14m y 8m en Matemáticas.

## Usar sin internet

- En línea: abrir la página publicada y, en Android, «Agregar a la pantalla principal». La app queda en caché.
- Un solo archivo: `descargas/osyc-concurso-docente-un-solo-archivo.html` funciona abierto directamente en el navegador.

## Construir

```
cd fuente
python3 build.py          # usa content/generales_rev.json y content/nuevas/*.json
python3 build.py --sync   # además copia las preguntas nuevas desde la carpeta de $OSYC_NUEVAS
```

Genera `index.html`, `sw.js` (caché versionada por el contenido), `manifest.webmanifest`, `icons/` y la descarga de un solo archivo. Los cambios de la revisión de preguntas están en `fuente/content/CAMBIOS_generales.md`.

## Fuentes y verificación

Las lecturas de referentes se escribieron leyendo los documentos del Ministerio de Educación (Guías 31, 34, 49 y 59, Estándares, DBA de Ciencias y Matemáticas) y las normas (Ley 115 de 1994, Decretos 1860 de 1994, 1965 de 2013, 1290 de 2009 y 1421 de 2017). Están en `fuente/content/referentes.json`, y sus casos en `fuente/content/nuevas/RF.json`.

**Perfil de Inglés.** 180 preguntas nuevas en `fuente/content/nuevas/ENA.json` (dominio de la lengua), `ENB.json` (lectura y discurso), `ENC.json` (didáctica) y `END.json` (evaluación y referentes), 151 de tercer nivel, con sus generadores en `fuente/content/nuevas/gen_en/`. La lectura «Inglés: Guía 22, DBA y currículo sugerido» (`fuente/content/referente_en.json`) solo aparece en ese modo; la de Estándares Básicos (Guía 7) solo en Ciencias y Matemáticas. Quedan por verificar: el nombre del nivel inferior a A1 en Saber 11 (A- o pre A1) y si se sigue reportando B+, los ejes del Currículo sugerido de 6.° a 11.° y el texto completo de los DBA de 6.° a 11.°.


La estructura y los tiempos del concurso de 2026 no estaban publicados al construir esta app. Las cifras de 2022 son solo referencia; la convocatoria vigente está en cnsc.gov.co.
