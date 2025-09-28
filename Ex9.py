t = float(input("Temperatura: "))
if t < 0:
    print("Congelante")
elif t <= 30:
    print("Agradável")
else:
    print("Quente")