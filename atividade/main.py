media = float(input('Digite a media final do aluno (0 a 10): '))
frequencia = float(input('Digite a frequencia do aluno (0 a 10): '))

if frequencia < 0.75:
    print("Resultado: Reprovado por frequencia.")
else:
    if media >= 7.0:
        print("Resultado: Aprovado.")
    else:
        print("Resultado: Reprovado por média.")               