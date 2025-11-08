def computepay(h, r):
    if h > 40:
        # Horas normales
        regular = 40 * r
        # Horas extra al 1.5 de la tarifa
        overtime = (h - 40) * (r * 1.5)
        pay = regular + overtime
    else:
        pay = h * r
    return pay

# Pedimos al usuario horas y tarifa
hrs = float(input("Enter Hours: "))
rate = float(input("Enter Rate: "))

# Llamamos a la función con los valores ingresados
p = computepay(hrs, rate)
print("Pay", p)