# gerenciador_tarefas.py

tarefas = []

def adicionar_tarefa():
    nome = input("Nome da tarefa: ")
    descricao = input("Descrição: ")
    prioridade = input("Prioridade (Alta, Média, Baixa): ")
    categoria = input("Categoria: ")
    
    tarefa = {
        "nome": nome,
        "descricao": descricao,
        "prioridade": prioridade.capitalize(),
        "categoria": categoria.capitalize(),
        "concluida": False
    }
    
    tarefas.append(tarefa)
    print("✅ Tarefa adicionada com sucesso!\n")

def listar_tarefas():
    if not tarefas:
        print("Nenhuma tarefa cadastrada.\n")
        return
    
    for i, tarefa in enumerate(tarefas, 1):
        status = "✅" if tarefa["concluida"] else "❌"
        print(f"{i}. [{status}] {tarefa['nome']} ({tarefa['prioridade']} | {tarefa['categoria']})")
        print(f"   Descrição: {tarefa['descricao']}\n")

def marcar_como_concluida():
    listar_tarefas()
    try:
        indice = int(input("Digite o número da tarefa a ser marcada como concluída: "))
        if 1 <= indice <= len(tarefas):
            tarefas[indice - 1]["concluida"] = True
            print("✅ Tarefa marcada como concluída.\n")
        else:
            print("Número inválido.\n")
    except ValueError:
        print("Entrada inválida. Digite um número.\n")

def listar_por_prioridade():
    prioridade = input("Filtrar por prioridade (Alta, Média, Baixa): ").capitalize()
    filtradas = [t for t in tarefas if t["prioridade"] == prioridade]
    if not filtradas:
        print("Nenhuma tarefa com essa prioridade.\n")
        return
    for t in filtradas:
        status = "✅" if t["concluida"] else "❌"
        print(f"[{status}] {t['nome']} ({t['categoria']}) - {t['descricao']}")

def listar_por_categoria():
    categoria = input("Filtrar por categoria: ").capitalize()
    filtradas = [t for t in tarefas if t["categoria"] == categoria]
    if not filtradas:
        print("Nenhuma tarefa com essa categoria.\n")
        return
    for t in filtradas:
        status = "✅" if t["concluida"] else "❌"
        print(f"[{status}] {t['nome']} ({t['prioridade']}) - {t['descricao']}")

def exibir_menu():
    print("\n=== MENU DE TAREFAS ===")
    print("1. Adicionar tarefa")
    print("2. Listar tarefas")
    print("3. Marcar tarefa como concluída")
    print("4. Listar tarefas por prioridade")
    print("5. Listar tarefas por categoria")
    print("0. Sair")

def main():
    while True:
        exibir_menu()
        opcao = input("Escolha uma opção: ")
        
        if opcao == "1":
            adicionar_tarefa()
        elif opcao == "2":
            listar_tarefas()
        elif opcao == "3":
            marcar_como_concluida()
        elif opcao == "4":
            listar_por_prioridade()
        elif opcao == "5":
            listar_por_categoria()
        elif opcao == "0":
            print("👋 Saindo do programa. Até mais!")
            break
        else:
            print("❌ Opção inválida.\n")

if __name__ == "__main__":
    main()
