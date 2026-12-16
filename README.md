# OSYC · Concurso docente 2026

App de estudio sin internet para el concurso docente (Colombia), con dos modos que se eligen al entrar y se cambian desde el encabezado:

- **Ciencias Naturales y Educación Ambiental**
- **Matemáticas**

Cada modo tiene su propio avance, estadísticas, repaso de errores, simulacros, sesión en pausa y copia de seguridad. Lo que se hace en un modo no aparece en el otro.

## Qué trae

- Componentes comunes en los dos modos: Conocimientos pedagógicos, Psicotécnica, Lectura crítica y Razonamiento cuantitativo.
- Componente disciplinar del modo (Ciencias o Matemáticas).
- Preguntas de tres opciones (A, B, C) con justificación, por qué fallan las otras opciones, regla y familia de razonamiento.
- Niveles 1, 2 y 3 revisados por familia; se puede practicar o hacer simulacros solo de tercer nivel.
- Simulacro tipo examen: 140 preguntas en 300 minutos (48 pedagógicas, 26 psicotécnicas, 12 de lectura crítica, 12 de razonamiento cuantitativo, 42 disciplinares), una por familia, con prioridad al tercer nivel. Es una referencia de práctica, no la estructura oficial de 2026.
- Simulacros a la medida desde 5 preguntas, con mezcla de niveles, tiempo y retroalimentación inmediata opcional.
- Pausar y retomar, repaso por simulacro, repaso espaciado, modo oscuro, exportar e importar el avance.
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

La estructura y los tiempos del concurso de 2026 no estaban publicados al construir esta app. Las cifras de 2022 son solo referencia; la convocatoria vigente está en cnsc.gov.co.
