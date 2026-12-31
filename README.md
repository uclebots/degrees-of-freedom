# Análisis de Respuestas a Publicaciones en X

Este trabajo utiliza el conjunto de datos empleado en el estudio <em>Assessing the Impact of Contextual Information in Hate Speech Detection</em>[2].

Los datos fueron recopilados entre marzo de 2020 y marzo de 2021, en el contexto de la pandemia de COVID-19, período caracterizado por un incremento del discurso de odio en las redes sociales. El conjunto de datos comprende publicaciones realizadas en Twitter (actualmente X) [3] por los medios de comunicación argentinos La Nación, Clarín, Infobae, Perfil y Crónica, junto con sus respectivas respuestas de primer orden [1]. Para la construcción del corpus, se consideraron exclusivamente aquellas publicaciones que contenían enlaces a artículos periodísticos relacionados con la pandemia y más de cincuenta respuestas.

El presente trabajo tiene como objetivo evaluar y comparar el desempeño de distintas técnicas de aprendizaje automático aplicadas a la detección de contenido discriminatorio en comentarios textuales. Esta tarea se enmarca en el ámbito del procesamiento del lenguaje natural (PLN) y se encuentra estrechamente vinculada con el análisis de sentimientos, cuyos fundamentos se desarrollan en los apartados siguientes. 

Para llevar a cabo este estudio comparativo, se propone evaluar tres enfoques de clasificación:  Naive Bayes, los árboles de decisión y un modelo basado en técnicas de aprendizaje profundo (deep learning). La selección de estos métodos permitirá contrastar el rendimiento de algoritmos tradicionales de aprendizaje automático con el de arquitecturas de redes neuronales en la identificación de expresiones discriminatorias.

## Análisis de Sentimientos

El análisis de sentimientos constituye un área del procesamiento del lenguaje natural (PLN) orientada a identificar e interpretar el tono y la polaridad de las opiniones expresadas en textos sobre una temática determinada [4]. En el contexto del presente trabajo, se aborda la identificación de expresiones de carácter discriminatorio en comentarios realizados en respuesta a publicaciones de la red social Twitter (actualmente X), mediante su clasificación en dos categorías: discriminatorios y no discriminatorios.

En el artículo *A survey on sentiment analysis and its applications*[4] se identifican cinco etapas fundamentales que, en términos generales, son comunes a los distintos enfoques del análisis de sentimientos:
1. Recolección de datos
1. Preprocesamiento
1. Extracción de características
1. Clasificación semántica
1. Evaluación de desempeño

Asimismo, los autores distinguen cuatro enfoques principales para abordar el análisis de sentimientos [4]:
1. Híbrido
1. Aprendizaje automático
1. Aprendizaje profundo
1. Basado en léxico

El alcance del presente estudio se limita a la evaluación y comparación de técnicas pertenecientes a los enfoques de aprendizaje automático y aprendizaje profundo. Una de las particularidades de este último radica en su capacidad para aprender automáticamente representaciones relevantes de los datos, lo que permite reducir la necesidad de aplicar técnicas explícitas de preprocesamiento y, en determinados casos, avanzar directamente desde la recolección de datos hacia la extracción de características [4].

## Clasificación Binaria

En el contexto de aprendizaje automático, se trata de un problema de clasificación binaria [6]. Con el objetivo de obtener métricas para medir el desempeño de los algoritmos se deben obtener la cantidad de comentarios que corresponden a las cuatro categorías de la siguiente matriz de confusión:

|Clase|Clasificado como positivo (discriminatorio)|Clasificado como negativo (No discriminatorio)|
|-|-|-|
|Positivo (Discriminatorio)|Verdadero Positivo (tp)|Falso Negativo (fn)|
|Negativo (No discriminatorio)|Falso Positivo (fp)|Verdadero Negativo (tn)|

Una vez obtenidas las cantidades tp, fn, fp y tn, se pueden calcular las métricas usadas para evaluar los algoritmos de clasificación de textos.

Precisión: la proporción de verdaderos positivos en los comentarios clasificados como positivos. $$Precisión = \frac{tp}{tp+fp}$$

Sensibilidad (recall): el número de verdaderos positivos sobre el número total de comentarios discriminatorios en la muestra. $$Sensibilidad = \frac{tp}{tp+fn}$$

Medida F: es una relación entre la precisión y la sensibilidad ponderada por un parámetro $\beta$ que establece la importancia relativa entre ambas medidas.
|Medida|Valor de $\beta$|Interpretación|
|-|-|-|
|$F_{0.5}$|0.5|Precisión más importante que sensibilidad.|
|$F_{1}$|1|Misma importancia a la precisión que a la sensibilidad.|
|$F_{1}$|2|Mayor importancia a la sensibilidad|

$$F = \frac{(\beta^2+1)tp}{(\beta^2+1)tp+\beta^2fn+fp}$$

$$F_1 = \frac{(1^2+1)tp}{(1^2+1)tp+1^2fn+fp} = \frac{2tp}{2tp+fn+fp}$$
Expandiendo $2tp = tp + tp$ y multiplicando numerador y denominador por $tp$:
$$F_1 =2\frac{tp}{tp+fn+tp+fp}=2 \frac{tp^2}{tp[(tp+fn)+(tp+fp)]}$$
Dividiendo numerador y denominador por $(tp+fn)(tp+fp)$:
$$F_1 =2 \frac{\frac{tp^2}{(tp+fp)(tp+fn)}}{\frac{tp[(tp+fn)+(tp+fp)]}{(tp+fp)(tp+fn)}}=2\frac{\frac{tp}{(tp+fp)}\frac{tp}{(tp+fn)}}{\frac{tp}{tp+fp}+\frac{tp}{tp+fn}}=2\frac{Precisión . Sensibilidad}{Precisión+Sensibilidad}$$
### Algoritmos

#### Naive Bayes
TODO: Agregar descripción
#### Árboles de Decisión
TODO: Agregar descripción
#### Cuál de Deep Learning?

## Diccionario de Datos

|Columna|Descripción|
|-------|-----------|
|id|Identificador de respuesta.|
|title|Título de la publicación.|
|text|Texto de la respuesta.|
|context_tweet|Publicación del medio de comunicación.|
|body|Texto completo del artículo en el sitio de noticias.|
|HATEFUL|Etiqueta de discurso de odio: 0-No, 1-Si.|
|CALLS|Etiqueta de llamada a la violencia: 0-No, 1-Si.|
|WOMEN|Etiqueta de discurso en contra de las mujeres: 0-No, 1-Si.|
|LGBTI|Etiqueta de discurso en contra de la comunidad LGBTI: 0-No, 1-Si.|
|RACISM|Etiqueta de discurso en contra de una etnia: 0-No, 1-Si.|
|CLASS|Etiqueta de discurso en contral de una clase social: 0-No, 1-Si.|
|POLITICS|Etiqueta de discurso en contra de un partido político: 0-No, 1-Si.|
|DISABLED|Etiqueta de discurso en contra de las personas discapacitadas: 0-No, 1-Si.|
|APPEARANCE|Etiqueta de discurso en contra de personas con cierta apariencia física: 0-No, 1-Si.|
|CRIMINAL|Etiqueta de discurso en contra de delincuentes o presos: 0-No, 1-Si.|

## Limpieza de Comentarios

Como etapa previa a la aplicación de técnicas de clasificación automática para la detección de discurso discriminatorio, resulta necesario realizar un preprocesamiento de los textos [4]. En el contexto de este trabajo, dicho procedimiento se aplica a los comentarios que conforman el corpus de estudio.

1. Eliminar URLs
1. Eliminar hashtags
1. Eliminar menciones
1. Eliminar espacios y comillas
1. Eliminar vocales repetidas (ej. amooooor)
1. Reemplazar emoticones por palabras que los representen (ej.. reemplazar :) con sonrisa)
1. Reemplazar negaciones (aplica a Español?)
1. Reemplazar slang
1. Reemplazar variaciones de palabras con su raíz. 

## Referencias
1. Perez, J., Luque, F., Zayat, D., Kondratzky, M., Moro, A., Serrati, P., Zajac, J., Miguel, P., 		Debandi, N., Grabano, A. y Cotik, V. (2023). Assessing the Impact of Contextual 		Information in Hate Speech Detection. IEEE Access.
\
https://ieeexplore.ieee.org/stamp/stamp.jsp?tp=&arnumber=10076443
1. Pérez, J., Cotik, V., Luque, F., Moro, A., Serrati, Pablo., Miguel, P., Debandi, N., Gravano, A. 	(2024). Contextualized Hate Speech. Consejo Nacional de Investigaciones 		Científicas y Técnicas. (dataset).\
http://hdl.handle.net/11336/235509
1. When Did Twitter Become X? (2026).\
https://tweetfull.com/blog/when-did-twitter-become-x-timeline-dates-and-key-changes/
1. Al-Qablan, T.A., Mohd Noor, M., Al-Betar, M.A. et al. (2023). A survey on sentiment analysis and its applications. Neural Comput & Applic 35, 21567–21601. 
https://doi.org/10.1007/s00521-023-08941-y
1. Vajjala, S., Majumder, B., Gupta, A., & Surana, H. (2020). Practical natural language processing: A comprehensive guide to building real-world NLP systems. O'Reilly Media.
1. Sokolova, M., Lapalme, G. (2009). A systematic analysis of performance measures for 		classification tasks. Information Processing & Management, 45(4), 427–437.  
https://doi.org/10.1016/j.ipm.2009.03.002 