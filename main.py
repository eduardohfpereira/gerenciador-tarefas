tarefas = []

def menu():
    print("==========================")
    print("   GERENCIADOR DE TAREFAS ")
    print("==========================")
    print("1. Adicionar tarefa")
    print("2. Listar tarefas")
    print("3. Sair")
    print("==========================")

while True:
    menu()
    opcao = input("Escolha uma opção: ")

    if opcao == "1":
        tarefa = input("Digite a tarefa: ")
        tarefas.append(tarefa)
        print(f"Tarefa '{tarefa}' adicionada com sucesso!")

    elif opcao == "2":
        if len(tarefas) == 0:
            print("Nenhuma tarefa cadastrada.")
        else:
            print("\nSuas tarefas:")
            for i, tarefa in enumerate(tarefas):
                print(f"{i + 1}. {tarefa}")

    elif opcao == "3":
        print("Saindo...")
        break

    else:
        print("Opção inválida!")