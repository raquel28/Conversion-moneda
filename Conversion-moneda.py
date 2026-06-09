tipo_cambio_eur_a_mxn = 20.12
tipo_cambio_usd_a_mxn = 17.43


tipo_conversion = input("Ingrese la moneda origen para la conversión (EUR/USD): ").upper()

monto_a_convertir = int(input("Ingrese el monto a convertir: "))

if tipo_conversion == "EUR":
    resultado = monto_a_convertir * tipo_cambio_eur_a_mxn
    print("El resultado de la conversión de EUR a MXM es: ", resultado)
elif tipo_conversion == "USD":
    resultado = monto_a_convertir * tipo_cambio_usd_a_mxn
    print("El resultado de la conversión de USD a MXM es: ", resultado)
else:
    print("Nos está disponible este tipo de conversión")