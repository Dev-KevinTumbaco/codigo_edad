from datetime import date


def pedir_fecha() -> date:
    while True:
        texto = input("Ingresa tu fecha de nacimiento (AAAA-MM-DD): ").strip()
        try:
            return date.fromisoformat(texto)
        except ValueError:
            print("Formato no válido. Usa AAAA-MM-DD, por ejemplo: 1998-07-15.")


def calcular_edad(nacimiento: date, hoy: date | None = None) -> int:
    if hoy is None:
        hoy = date.today()

    edad = hoy.year - nacimiento.year

    if (hoy.month, hoy.day) < (nacimiento.month, nacimiento.day):
        edad -= 1
    return edad


if __name__ == "__main__":
    fecha_nac = pedir_fecha()
    hoy = date.today()

    if fecha_nac > hoy:
        print("La fecha de nacimiento no puede ser futura.")
    else:
        edad = calcular_edad(fecha_nac, hoy)
        print(f"Tienes {edad} años.")