#Por qué def + return es tan importante para la IA:
# cada "herramienta" (tool) que le des a un agente de inteligencia artificial 
# (por ejemplo, una función para consultar una base de datos o calcular un precio)
#  será exactamente una función en Python con def que recibe parámetros y devuelve un resultado con return.

def computepay(h, r):
    if h <= 40:
        pay = h * r
    else:
        regular_pay = 40 * r
        overtime_pay = (h - 40) * (r * 1.5)
        pay = regular_pay + overtime_pay
    return pay

hrs = input("Enter Hours: ")
rate = input("Enter Rate: ")

h_f = float(hrs)
r_f = float(rate)

p = computepay(h_f, r_f)
print("Pay", p)
