# ---------- Configuração das gramáticas ----------
# G = <V, Σ, R, S>
# R é uma lista de regras (variável, produção); a numeração é a posição + 1.
# A produção vazia "" representa ε.

# Regras da gramática
regras = [
    ("A", "0A1"),   # regra 1
    ("A", "B"),     # regra 2
    ("B", "#"),     # regra 3
]

estado = "A"

while True:
    print("\nEstado atual:", estado)

    # Ver quais regras podem ser usadas
    habilitadas = []
    for i in range(len(regras)):
        if regras[i][0] in estado:
            habilitadas.append(i)

    # Se não há regras habilitadas, o programa termina
    if len(habilitadas) == 0:
        print("Não há mais regras. Fim!")
        break

    print("Regras habilitadas:")
    for i in habilitadas:
        print(i + 1, ":", regras[i][0], "->", regras[i][1])

    # Pedir a regra até o usuário escolher uma válida
    escolha = int(input("Digite o número da regra: "))
    while (escolha - 1) not in habilitadas:
        escolha = int(input("Número inválido. Tente de novo: "))

    # Aplicar a regra escolhida
    lado_esq = regras[escolha - 1][0]
    lado_dir = regras[escolha - 1][1]
    pos = estado.index(lado_esq)                  # onde está a variável
    estado = estado[:pos] + lado_dir + estado[pos + 1:]  # troca ela
