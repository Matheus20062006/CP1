a = float(input("A:"))
b = float(input("B:"))
o = input("Operação (+ - * /):")
if o == "+":
    print(a+b)
elif o == "-":
    print(a-b)
elif o == "*":
    print(a*b)
elif o == "/":
    print(a/b)
else:
    print("Inválido")