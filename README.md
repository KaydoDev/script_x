# Conversor de ID de Tweet a Fecha de Publicación

Este repositorio contiene un script en Python que permite convertir un ID de tweet (conocido como Snowflake ID) en la fecha y hora exacta en que fue publicado el tweet. El programa incluye validación de IDs, manejo de errores y una interfaz interactiva para que el usuario pueda consultar múltiples IDs fácilmente.

---

## ¿Qué es un Snowflake ID?

Twitter utiliza un sistema llamado **Snowflake** para generar identificadores únicos para cada tweet, usuario, mensaje, etc. Estos IDs son números enteros de 64 bits que contienen información codificada, incluyendo:

- Un timestamp (marca de tiempo) que indica cuándo se creó el objeto.
- Un identificador de máquina o proceso.
- Un número secuencial para evitar colisiones.

El formato Snowflake permite que, a partir del ID, se pueda extraer la fecha y hora aproximada de creación del tweet sin necesidad de consultar la API de Twitter.

---

## Explicación del Código

### 1. Validación del ID (`is_valid_snowflake_id`)

Esta función verifica si el ID proporcionado parece un Snowflake válido. Para ello:

- Comprueba que el ID sea un entero.
- Que sea mayor que un mínimo teórico (2^22), ya que los bits menos significativos se usan para otros fines.
- Que no supere el máximo valor permitido para 64 bits.

Esto ayuda a evitar errores al procesar IDs inválidos o mal formateados.

---

### 2. Conversión del ID a Fecha (`tweet_id_to_date`)

Esta función realiza la conversión clave:

- Define la época de Twitter en milisegundos desde Unix epoch:  
  \[ \text{Twitter Epoch} = 1288834974657 \text{ ms} \]  
  (corresponde al 4 de noviembre de 2010, 01:42:54.657 UTC)
  
- Extrae el timestamp relativo del ID desplazando 22 bits a la derecha, ya que los 41 bits más significativos representan el tiempo en milisegundos desde la época de Twitter.

- Suma el timestamp relativo a la época para obtener el timestamp absoluto en milisegundos.

- Convierte este valor a segundos para crear un objeto `datetime` en UTC, que representa la fecha y hora de creación del tweet.

---

### 3. Interfaz de Usuario (`main`)

El script ofrece una interfaz simple en consola:

- Muestra un mensaje de bienvenida y explicación.
- Permite al usuario ingresar múltiples IDs de tweet para consultar sus fechas.
- El usuario puede salir en cualquier momento ingresando el número `0`.
- Maneja errores y entradas inválidas mostrando mensajes claros.

---

## Ejemplo de Uso

Ejecutando el script, el usuario puede ingresar un ID como:

```
Ingresa un ID de tweet (o 0 para salir): 138700883268603904
El tweet con ID 138700883268603904 fue creado el: 30/11/2010 13:37:10 UTC
```

---

## ¿Por qué es útil este script?

- Permite obtener la fecha de creación de un tweet sin necesidad de usar la API de Twitter.
- Es útil para análisis de datos, auditorías o simplemente para conocer cuándo se publicaron ciertos tweets.
- Facilita el trabajo con grandes conjuntos de datos que solo contienen IDs de tweets.

---

## Requisitos

- Python 3.x
- No requiere librerías externas.

---

## Cómo ejecutar

Clona el repositorio y ejecuta:

```bash
python tweet_id_to_date.py
```

Sigue las instrucciones en pantalla para ingresar IDs y obtener fechas.

---

Si necesitas ayuda o quieres contribuir, no dudes en abrir un issue o pull request.
