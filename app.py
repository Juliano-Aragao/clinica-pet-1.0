from tabulate import tabulate
import os




codigo_tutor = 1004
codigo_pet = 5003

def cls():
    os.system("cls" if os.name == "nt" else "clear")

dados_tutor = [
    {"cod_tutor":1000, "nome_tutor":"Vida Animal Pet"},
    {"cod_tutor":1001, "nome_tutor":"Maria Oliveira"},
    {"cod_tutor":1002, "nome_tutor":"João Pereira"},
    {"cod_tutor":1003, "nome_tutor":"Ana Souza"},
    {"cod_tutor":1004, "nome_tutor":"Carlos Henrique"}
]

dados_pet = [
    {
        "cod_pet": 5001,"nome_pet": "Rex","cod_tutor": 1000},
    {
        "cod_pet": 5002,"nome_pet": "Luna","cod_tutor": 1001},
    {
        "cod_pet": 5003,"nome_pet": "Thor","cod_tutor": 1002}
]


def cadastrar_tutor():
    cls()
    global codigo_tutor

    codigo_tutor +=1
    
    nome_tutor = input("nome tutor: ")

    novo_tutor ={
        "cod_tutor":codigo_tutor,
        "nome_tutor":nome_tutor
    }

    dados_tutor.append(novo_tutor)

    print("*"*20)

    listar_tutor()

def listar_tutor():
    cls()
    linhas = []
    for tutor in dados_tutor:
        # Conta quantos pets estão vinculados a este tutor
        qtd_pets = sum(1 for pet in dados_pet if pet["cod_tutor"] == tutor["cod_tutor"])
        linhas.append([tutor["cod_tutor"], tutor["nome_tutor"], qtd_pets])

    cabecalho = ["Código Tutor", "Nome Tutor", "Qtd Pets"]
    print(tabulate(linhas, headers=cabecalho, tablefmt="grid", colalign=("center",)*len(cabecalho)))


"""def buscar_cod_tutor():
    
    codigo = int(input("Codigo do tutor: "))
    
    resultado = next(
        (tutor for tutor in dados_tutor if tutor.get("cod_tutor") == codigo),
        None
    )

    if resultado:
        print("Tutor encontrado:", resultado["nome_tutor"])
    else:
        print("Nenhum tutor encontrado com esse código.")
"""

def buscar_cod_tutor():
    try:
        codigo = int(input("Código do tutor: "))  # entrada como int
    except ValueError:
        print("Digite apenas números!")
        return None

    resultado = next(
        (tutor for tutor in dados_tutor if tutor.get("cod_tutor") == codigo),  # chave correta
        None
    )

    if resultado:
        print("Tutor encontrado:", resultado["nome_tutor"])
        return int(resultado["cod_tutor"])  # garante retorno como int
    else:
        print("Nenhum tutor encontrado com esse código.")
        return None


def cadastrar_pet():
    global codigo_pet
    codigo_pet += 1
    codigo_pet = int(codigo_pet)
    nome = input("Nome do pet: ")

    codigo_tutor = buscar_cod_tutor()  # recebe o retorno da função

    if codigo_tutor is None:
        print("Não foi possível cadastrar o pet sem tutor válido.")
        return

    novo_pet = {
        "cod_pet": codigo_pet,
        "nome_pet": nome,
        "cod_tutor": codigo_tutor
    }

   

    #print("Pet cadastrado com sucesso:", novo_pet)

    dados_pet.append(novo_pet)

def listar_pet():
    cls()
    # Monta uma lista combinando pet + nome do tutor
    linhas = []
    for pet in dados_pet:
        tutor = next((t for t in dados_tutor if t["cod_tutor"] == pet["cod_tutor"]), None)
        nome_tutor = tutor["nome_tutor"] if tutor else "Tutor não encontrado"
        linhas.append([pet["cod_pet"], pet["nome_pet"], pet["cod_tutor"], nome_tutor])

    cabecalho = ["Código Pet", "Nome Pet", "Código Tutor", "Nome Tutor"]
    print(tabulate(linhas, headers=cabecalho, tablefmt="grid", colalign=("center",)*len(cabecalho)))


def relatorio_completo():
    cls()
    linhas = []
    for tutor in dados_tutor:
        # pega todos os pets desse tutor
        pets_do_tutor = [pet["nome_pet"] for pet in dados_pet if pet["cod_tutor"] == tutor["cod_tutor"]]
        qtd_pets = len(pets_do_tutor)
        nomes_pets = ", ".join(pets_do_tutor) if pets_do_tutor else "Nenhum pet"

        linhas.append([tutor["cod_tutor"], tutor["nome_tutor"], qtd_pets, nomes_pets])

    cabecalho = ["Código Tutor", "Nome Tutor", "Qtd Pets", "Pets"]
    print(tabulate(linhas, headers=cabecalho, tablefmt="grid", colalign=("center",)*len(cabecalho)))

   
opcoes = {
    "1": cadastrar_tutor,
    "2": cadastrar_pet,
    "3": listar_tutor,
    "4": listar_pet,
    "5": relatorio_completo   
}


def menu():
    while True:
        cls()
        print(" ________________________________________")
        print("|                                        |")
        print("|         Clinica Pet Mais               |")
        print("|________________________________________|")
        print("|                                        |")
        print("|   1 _      Cadastrar Tutor             |")
        print("|   2 _      Cadastrar Pet               |")
        print("|   3 _      Listar Tutor                |")
        print("|   4 _      Listar Pets                 |")
        print("|   5 _      Relatório Completo          |")
        print("|   6 _      Sair                        |")
        print("|________________________________________|")

        opcao = input("\nEscolha a opção: ")

        if opcao in opcoes:
            opcoes[opcao]()  # chama a função correspondente
            input("Digite enter para continuar")
        elif opcao == "6":
            print("Saindo do sistema...")
            break
        else:
            print("Opção inválida, tente novamente.")
            input("Digite enter para continuar")




menu()