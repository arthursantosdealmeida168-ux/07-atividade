num1 = float(input('Digite o primeiro número: '))
num2 = float(input('Digite o segundo número: '))
op = input('Operação (+ - * /): ')

if op == "+":
   resultado = num1 + num2
   print(f"{num1} + {num2} = {resultado}")

elif op == "-":
    resultado = num1 - num2
    print(f"{num1} - {num2} = {resultado}")

elif op == "*":
    resultado = num1 * num2
    print(f"{num1} * {num2} = {resultado}")

elif op == "/":   
    if num2 == 0:
        print("Erro: não é possível dividir por zero.")
    else:
        resultado = num1 / num2
        print(f"{num1} / {num2} = {resultado:.2f}")

else:
    print("Erro: operação inválida. Utilize apenas +, -, * ou /.")