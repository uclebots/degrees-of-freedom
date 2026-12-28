# Pruebas Iniciales
## Dependencias
1. pandas
1. pyarrow
1. scikit-learn
1. nltk
1. emoji
1. demoji
1. tidyX

Para el funcionamiento de TidyX es necesario bajar el paquete del idioma Español para lematización. En este proyecto, la biblioteca se usa para lematización y eliminación de letras repetidas.

```
python -m spacy download es_core_news_sm
```

## Pre-procesamiento de Tweets
### Reemplazo de Emojis

Los emojis están representados digitalmente por uno o más códigos Unicode. Estos códigos son identificadores numéricos del estándar Unicode [1]. El estándar incluye la lista completa de emojis soportados con su significado en el idioma inglés [2].
El Repositorio de Datos Locales Comunes de Unicode (CLDR) proporciona nombres cortos para cada emoji, facilitando su referencia y uso en diferentes idiomas y plataformas [3]. 
Los emojis con tono de piel están compuestos por el emoji y un código unicode para el tono de piel.

|Tono|Unicode|Significado|
|----|-------|-----------|
|&#x1F3FB;|U+1F3FB|Tono claro|
|&#x1F3FC;|U+1F3FC|Tono medio claro|
|&#x1F3FD;|U+1F3FD|Tono medio|
|&#x1F3FE;|U+1F3FE|Tono medio oscuro|
|&#x1F3FF;|U+1F3FF|Tono oscuro|


#### Paquetes evaluados

La última versión estable de Python hasta el momento, es 3.15 lanzada en octubre de 2026. La tabla a continuación incluye las bibliotecas evaluadas para la identificación y reemplazo de emojis.

|Paquete|Español|Versión|Versión Python|Lanzamiento|Documentación|
|-------|-------|-------|--------------|-----|----|
|demoji |No|2.0.0  |>=3.10 <3.15  |Abril 2026|https://github.com/bsolomon1124/demoji/blob/master/README.md|
|emoji|Si|2.16.0|>=3.8|Septiembre 2026|https://carpedm20.github.io/emoji/docs/|

La biblioteca demoji fue descartada por no proveer una traducción al idioma español que es de interés en este proyecto. Queda pendiente evaluar si existe una traducción de emojis en español rioplatense consistente con el dialecto usado por los autores de los tweets.

#### Herramientas Desarrolladas

Listado de emojis en el dataset y su significado en español.

Esta herramienta lista los emojis [incluyendo tono de piel](emojis_skin_tone.csv) y [sin tono de piel](./emojis.csv).
```
usage: python -m misa.config.tools.emojis [-h] [--all] [--no-skin-tone] [--filename FILENAME]

Emoji Tool

options:
  -h, --help           show this help message and exit
  --all                Busca todos los emojis en la base de datos
  --no-skin-tone       Todos los emojis sin tono de piel
  --filename FILENAME  Archivo de salida
```

## Referencias

1. The Unicode Standard. https://www.unicode.org/standard/standard.html
1. Full Emoji List, v18.0. https://www.unicode.org/emoji/charts/full-emoji-list.html
1. Unicode CDLR Project. https://cldr.unicode.org/