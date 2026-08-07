frase = input("Frase: ")

palavras = frase.split()

# Conta a frequência das palavras
contagem = {}

for palavra in palavras:
    contagem[palavra] = contagem.get(palavra, 0) + 1

ordenado = sorted(contagem.items(), key=lambda item: item[1], reverse=True)

print("\n=== Frequência de palavras ===")
for palavra, quantidade in ordenado:
    print(f"{palavra} : {quantidade}x")


print(f"\nTotal de palavaras: {len(palavras)}")
print(f"Palavras únicas: {len(contagem)}")

if ordenado:
    print(f"Plavara mais frequente: {ordenado[0][0]} ({ordenado[0][1]}x)")
else:
    print("Palavra mais frequente: Nenhuma")    