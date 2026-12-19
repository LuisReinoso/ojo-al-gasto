# Revise la transparencia de su municipio: guía para voluntarios

Esta guía es para personas que no programan. Necesita un navegador, una hoja de cálculo y unas dos horas por municipio.

Usted revisa si la entidad publica lo que la ley le obliga a publicar cada mes. No juzga a nadie. Anota lo que encuentra y lo que no encuentra.

> Una alerta no es una acusación. Una alerta le dice dónde mirar.

Esta revisión es control social (Constitución, art. 95). No es una veeduría registrada ante el CPCCS. Si quiere formar una veeduría, consulte el procedimiento del CPCCS.

## Qué necesita

1. La plantilla [revision-transparencia.csv](https://github.com/LuisReinoso/ojo-al-gasto/blob/main/docs/plantillas/revision-transparencia.csv). Ábrala en Google Sheets, Excel o LibreOffice.
2. El [Portal Nacional de Transparencia](https://transparencia.dpe.gob.ec) de la Defensoría del Pueblo.
3. La página web de la entidad.

## Qué dice la ley

La LOTAIP (RO 2.º Supl. 245, 7-feb-2023) obliga a cada entidad pública a publicar información cada mes, en datos abiertos:

- El art. 19 fija 24 numerales para todas las entidades.
- El art. 24 agrega obligaciones para los GAD: actas del concejo y de sus comisiones, planes de desarrollo y de uso del suelo, y trámites de sus servicios.
- La información del art. 19 debe estar disponible sin ningún requisito previo. La Corte Constitucional declaró inconstitucional la Disposición Transitoria Novena (RO S. 367, 29-may-2024).

Textos y enlaces en el [marco legal](marco-legal.md).

## Pasos

1. Escriba en la plantilla el nombre de la entidad y la fecha de su revisión.
2. Elija un mes para revisar. Use el penúltimo mes cerrado: el último puede estar todavía en su periodo de publicación.
3. Busque la entidad en el Portal Nacional de Transparencia.
4. Abra el mes elegido.
5. Para cada fila de la plantilla, busque ese numeral.
6. Escriba en la columna `publicado` una de estas palabras: `sí`, `no` o `incompleto`.
7. Copie en la columna `enlace` la dirección exacta del archivo que revisó.
8. Escriba en `nota` lo que vio, sin adjetivos. Ejemplo: "El archivo dice 'no aplica' y no explica por qué".
9. Haga lo mismo con las filas del art. 24 en la página web de la entidad.
10. Guarde una captura o una copia de cada archivo que no abre o que está vacío. Las páginas cambian.

## Cómo resumir

Cuente cuántos numerales tienen `sí`, cuántos `incompleto` y cuántos `no`. Escriba el resultado así: "En octubre de 2026, el Municipio de X publicó 18 de 24 numerales del art. 19. Faltan los numerales 9, 11 y 17".

No sume puntos ni haga un índice con pesos. Un índice con pesos inventados puede ordenar mal a las entidades. Así le pasó a [tenderwatch](https://github.com/ManvGit17/tenderwatch), un proyecto de Paraguay: según su README, su puntaje de reglas con pesos no ordenó a los proveedores mejor que el azar (AUC 0,42, revisado el 19-dic-2026). Cuente y muestre lo que falta.

## Qué hacer con lo que falta

1. Revise otra vez el mes siguiente. Un archivo puede faltar por un error puntual.
2. Si sigue faltando, pida la información con una solicitud de acceso. Use la [solicitud en línea de Ojo al Gasto](https://luisreinoso.dev/ojo-al-gasto/solicitud.html): sus datos no salen de su equipo.
3. Si la entidad no publica ni responde, puede presentar una queja ante la Defensoría del Pueblo (Reglamento LOTAIP, art. 26).

## Datos personales

**AVISO:** algunos numerales tienen datos de personas. El numeral 2 trae el distributivo de personal y el 3 las remuneraciones.

- Revise si el archivo existe y si está completo. No copie nombres, cédulas ni sueldos a su plantilla.
- No publique esos archivos ni partes de ellos, tampoco en capturas. Enlace al archivo oficial.
- Si guarda capturas de los numerales 2 o 3 como respaldo, no las comparta.
- Si un archivo muestra datos que no debería mostrar, como cédulas de ciudadanos, anótelo como "publica datos personales" y no lo copie. Avise a la entidad.

La LOPDP (art. 10) pide usar solo los datos necesarios para el fin. Para esta revisión, ese fin es saber si la entidad publica, no quién trabaja ahí.

## Cómo compartir el resultado

- Comparta la plantilla con sus columnas `publicado`, `enlace` y `nota`.
- Ponga la fecha de la revisión y el mes revisado.
- Diga qué no pudo revisar y por qué. Ejemplo: "El portal no cargó el 3 de noviembre".
- Antes de publicar una nota de prensa, lea [De una alerta a una nota](periodistas.md).
