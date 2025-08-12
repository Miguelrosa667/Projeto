import os
def limpar_tela(): #limpa a tela
    os.system("cls")

def escolha(mensagem): #garantir um numero valido, se nao ele vai ter q repetir
    valor = ""
    while True:
        valor = input(mensagem)
        if valor.isdigit(): #isdigit é para saber se é digito
            return int(valor)
        print("Digite um número válido.")

def escolher_sala(total_salas):
    print("Salas disponíveis:")
    for i in range(total_salas):
        print(f"{i+1} - Sala {i+1}") #lista das salas 
    sala = escolha(f"Escolha a sala (1-{total_salas}): ") #escolha das salas
    while not (1 <= sala <= total_salas): #numero invalido
        print(f"Digite um número válido entre 1 e {total_salas}.")
        sala = escolha(f"Escolha a sala (1-{total_salas}): ") 
    return sala - 1 #o numero vai estar a mais, por isso -1 

def colocar_alunos(salas, dentrodasala):
    print("Digite os nomes dos alunos. Digite '1' para parar.")
    while True: #permite adicionar varios nomes ate o usuário digitar 1
        nome = input("Nome do aluno (ou 1 para parar): ").capitalize()
        if nome == "1": #mas se o nome for 1, acaba 
            break #por isso o break, para "fechar" o codigo
        salas[dentrodasala].append(nome) #adicionar na sala os nomes digitados
    print("Alunos na sala:")
    for aluno in salas[dentrodasala]:
        print(f"- {aluno}") #printa os alunos na sala

def remover_aluno(salas, dentroda_sala):
    if len(salas[dentroda_sala]) == 0: #o len conta a quantidade de caracteres, se for 0:
        print("Não há alunos para remover.")
        return
    print("Alunos na sala:")
    for i, aluno in enumerate(salas[dentroda_sala], start=1): #faz o codigo comecar do 1 em vez de 0)
        print(f"{i} - {aluno}")
    num = escolha("Digite o número do aluno para remover: ")
    while not (1 <= num <= len(salas[dentroda_sala])):
        print(f"Digite um número válido entre 1 e {len(salas[dentroda_sala])}.")
        num = escolha("Digite o número do aluno para remover: ")
    removido = salas[dentroda_sala].pop(num - 1)
    print(f"{removido} removido.")

def registrar_presenca(salas, presencas, dentrodasala):
    if len(salas[dentrodasala]) == 0:
        print("Não há alunos para registrar presença.")
        return
    if len(presencas) < len(salas[dentrodasala]):
        for i in range(len(salas[dentrodasala]) - len(presencas)):
            presencas.append("Falta")
    for i, aluno in enumerate(salas[dentrodasala]):
        status = input(f"{aluno} (P/F): ").upper()
        if status == "P":
            presencas[i] = "Presente"
        elif status == "F":
            presencas[i] = "Falta"
        else:
            print("Entrada inválida, marcado como Falta.")
            presencas[i] = "Falta"
    print("Presenças registradas:")
    for i, aluno in enumerate(salas[dentrodasala]):
        print(f"{aluno}: {presencas[i]}")

def gerenciar_serie(numero_salas):
    limpar_tela()
    print(f"Série com {numero_salas} salas.")
    salas = [[] for _ in range(numero_salas)]
    presencas = [[] for _ in range(numero_salas)]
    continuar = 1
    while continuar == 1:
        # Chamando escolher_sala direto dentro das chamadas das funções
        print("O que deseja fazer?")
        print("1 - Colocar alunos")
        print("2 - Remover alunos")
        print("3 - Registrar presença")
        print("4 - Voltar ao menu")
        opcao = escolha("Escolha: ")
        while opcao not in [1, 2, 3, 4]:
            print("Escolha inválida, tente novamente.")
            opcao = escolha("Escolha: ")

        if opcao == 4:
            continuar = 0
        else:
            # Chama escolher_sala direto dentro da função que precisa do índice
            if opcao == 1:
                colocar_alunos(salas, escolher_sala(numero_salas))
            elif opcao == 2:
                remover_aluno(salas, escolher_sala(numero_salas))
            elif opcao == 3:
                salinha = escolher_sala(numero_salas)
                registrar_presenca(salas, presencas[salinha], salinha)

def iniciar_sistema():
    limpar_tela()
    print("Configuração do Sistema de Chamadas")
    num_series = 0
    while num_series == 0:
        entrada = input("Quantas séries você quer? ")
        if entrada.isdigit() and int(entrada) > 0:
            num_series = int(entrada)
        else:
            print("Digite um número válido maior que 0.")

    num_salas_por_serie = []
    for i in range(num_series):
        salas = 0
        while salas == 0:
            entrada = input(f"Quantas salas na série {i+1}? ")
            if entrada.isdigit() and int(entrada) > 0:
                salas = int(entrada)
            else:
                print("Digite um número válido maior que 0.")
        num_salas_por_serie.append(salas)

    continuar_geral = 1 #só uma varialvel para comecar
    
    while continuar_geral == 1:
        limpar_tela()
        print("Séries disponíveis:")
        for i in range(num_series):
            print(f"{i+1} - {i+1}ª Série com {num_salas_por_serie[i]} salas")
        escolha = int(input("Escolha uma série (ou 0 para sair): "))
        while not (0 <= escolha <= num_series):
            print(f"Digite um número válido entre 0 e {num_series}.")
            escolha = escolha("Escolha uma série (ou 0 para sair): ")
        if escolha == 0:
            print("Saindo do sistema.")
            continuar_geral = 0
        else:
            gerenciar_serie(num_salas_por_serie[escolha - 1])

iniciar_sistema()