import json
import os

ARQUIVO = "tarefas.json"

def carregar_tarefas():
    if os.path.exists(ARQUIVO):
        with open(ARQUIVO, "r") as f:
            return json.load(f)
    return []

def salvar_tarefas(tarefas):
    with open(ARQUIVO, "w") as f:
        json.dump(tarefas, f, indent=4)

def menu():
    print("==========================")
    print("   GERENCIADOR DE TAREFAS ")
    print("==========================")
    print("1. Adicionar tarefa")
    print("2. Listar tarefas")
    print("3. Concluir tarefa")
    print("4. Deletar tarefa")
    print("5. Sair")
    print("==========================")

tarefas = carregar_tarefas()

while True:
    menu()
    opcao = input("Escolha uma opção: ")

    if opcao == "1":
        tarefa = input("Digite a tarefa: ")
        tarefas.append({"nome": tarefa, "concluida": False})
        salvar_tarefas(tarefas)
        print(f"Tarefa '{tarefa}' adicionada com sucesso!")

    elif opcao == "2":
        if len(tarefas) == 0:
            print("Nenhuma tarefa cadastrada.")
        else:
            print("\nSuas tarefas:")
            for i, tarefa in enumerate(tarefas):
                status = "✓" if tarefa["concluida"] else "✗"
                print(f"{i + 1}. [{status}] {tarefa['nome']}")

    elif opcao == "3":
        if len(tarefas) == 0:
            print("Nenhuma tarefa cadastrada.")
        else:
            print("\nSuas tarefas:")
            for i, tarefa in enumerate(tarefas):
                print(f"{i + 1}. {tarefa['nome']}")
            num = input("Número da tarefa a concluir: ")
            if num.isdigit() and 1 <= int(num) <= len(tarefas):
                tarefas[int(num) - 1]["concluida"] = True
                salvar_tarefas(tarefas)
                print("Tarefa concluída!")
            else:
                print("Número inválido.")

    elif opcao == "4":
        if len(tarefas) == 0:
            print("Nenhuma tarefa cadastrada.")
        else:
            print("\nSuas tarefas:")
            for i, tarefa in enumerate(tarefas):
                print(f"{i + 1}. {tarefa['nome']}")
            num = input("Número da tarefa a deletar: ")
            if num.isdigit() and 1 <= int(num) <= len(tarefas):
                removida = tarefas.pop(int(num) - 1)
                salvar_tarefas(tarefas)
                print(f"Tarefa '{removida['nome']}' deletada!")
            else:
                print("Número inválido.")

    elif opcao == "5":
        print("Saindo...")
        break

    else:
        print("Opção inválida!")