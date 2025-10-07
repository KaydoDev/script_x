from datetime import datetime, timezone

def is_valid_snowflake_id(tweet_id):
    min_snowflake_id = 2**22
    return isinstance(tweet_id, int) and tweet_id > min_snowflake_id and tweet_id <= 2**64 - 1

def tweet_id_to_date(tweet_id):
    twitter_epoch_ms = 1288834974657  # Época correcta de Twitter (2010-11-04 01:42:54.657 UTC)

    if not is_valid_snowflake_id(tweet_id):
        raise ValueError(f"El ID {tweet_id} no parece ser un Snowflake válido.")

    timestamp_relative_ms = tweet_id >> 22
    timestamp_ms = timestamp_relative_ms + twitter_epoch_ms
    timestamp_s = timestamp_ms / 1000.0
    tweet_date = datetime.fromtimestamp(timestamp_s, tz=timezone.utc)

    return tweet_date

def main():
    print("¡Bienvenido al conversor de ID de tweet a fecha de publicación!")
    print("Puedes ingresar un ID de tweet para conocer su fecha de creación.")
    print("Para salir, ingresa el número 0 y presiona Enter.\n")

    while True:
        user_input = input("Ingresa un ID de tweet (o 0 para salir): ")
        if user_input == '0':
            print("Saliendo... ¡Gracias por usar el programa!")
            break
        try:
            tweet_id = int(user_input)
            date = tweet_id_to_date(tweet_id)
            print(f"El tweet con ID {tweet_id} fue creado el: {date.strftime('%d/%m/%Y %H:%M:%S UTC')}\n")
        except ValueError as e:
            print(f"Error: {str(e)}. Por favor ingresa un número válido.\n")

if __name__ == "__main__":
    main()
