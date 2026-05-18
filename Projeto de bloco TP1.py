from datetime import date

lista_tarefas = []
continuar = ''

def menu():
    """
    Exibe o menu principal do sistema de tarefas e captura a escolha do usuário

    Retorna:
        int: o número que corresponde a opção selecionada pelo usuário
    """
    print("="*5,"SISTEMA DE TAREFAS","="*5)
    print("1. Adicionar Tarefa")
    print("2. Listar Tarefas")
    print("3. Marcar tarefa como concluída")
    print("4. Remover Tarefa")
    print("5. Sair")
    print("="*30)

    opcao = int(input("Escolha uma opção: "))
    return opcao

def adicionar_tarefa(lista):
    """
    Solicita os dados de uma nova tarefa e os adiciona sequencialmente na lista

    Parâmetros:
        lista (list): A lista onde a tarefa será adicionada.
    """
    print("="*30)
    id_tarefa = input("Digite o ID da tarefa: ")
    descricao = input("Digite a descricao da tarefa: ")
    data_criacao = date.today()
    data_formatada = data_criacao.strftime("%d/%m/%Y")
    prazo_final = input("Digite o prazo final (ex: 20/05/2026): ")
    urgencia = input("A tarefa é urgente? [Sim/Não]: ")
    status = input("Digite o status da tarefa:")

    lista.append(id_tarefa)
    lista.append(descricao.capitalize())
    lista.append(data_formatada)
    lista.append(prazo_final)
    lista.append(urgencia.capitalize())
    lista.append(status.capitalize())
    

    print("Tarefa adicionada!")

def listar_tarefas(lista):
    """
    Mostra para o usuário as tarefas cadastradas formatadas numa tabela.
    Itera a lista saltando de 6 em 6 índices para extrair os dados.

    Parâmetros:
        lista (list): A lista onde a tarefa está contida.
    """
    if len(lista) == 0:
        print("Não há tarefas no momento")
        return
    print("\n" + "="*95)
    print(f"{'ID':<5} | {'Descrição':<25} | {'Criação':<12} | {'Prazo':<12} | {'Urgência':<10} | {'Status'}")
    print("-" * 95)
    for i in range(0,len(lista),6):
        id_tarefa = lista[i]
        descricao = lista[i+1]
        data = lista[i+2]
        prazo = lista[i+3]
        urgencia = lista[i+4]
        status = lista[i+5]
        print(f"{id_tarefa:<5} | {descricao:<25} | {data:<12} | {prazo:<12} | {urgencia:<10} | {status}")
    print("=" * 95 + "\n")

def marcar_concluida(lista):
    """
    Recebe o ID da tarefa que o usuário deseja concluir.
    Itera a lista de 6 em 6 índices até achar a tarefa com o ID fornecido pelo usuário.

    Parâmetros:
        lista (list): A lista onde a busca e alterações serão feitas.

    Retorna:
        Caso encontre, atualiza o Status correspondente ao ID para 'concluída'.
    """
    if len(lista) == 0:
        print("Não há tarefas para concluir no momento")
        return
    id_solicitado = str(input("Digite o ID da atividade que gostaria de concluir: "))
    for i in range(0,len(lista),6):
        if lista[i] == id_solicitado:
            lista[i+5] = "Concluída"
            print("="*30)
            print("Status atualizado para 'Concluída' com sucesso!")
            return
    print("ID da tarefa não encontrado")

def remover_tarefa(lista):
    """
    Recebe o ID da tarefa que o usuário deseja deletar.
    Itera a lista de 6 em 6 índices até achar a tarefa com o ID fornecido pelo usuário.

    Parâmetros:
        lista (list): A lista onde a tarefa será removida.

    Retorna:
        Apaga a fatia de 6 índices correspondentes aos dados daquela tarefa.
    """
    if len(lista) == 0:
        print("Não há tarefas para remover no momento")
        return
    id_remover = input("Digite o ID da tarefa que deseja remover: ")
    for i in range(0,len(lista),6):
        if lista[i] == id_remover:
            del lista[i:i+6]
            print("Tarefa removida com sucesso!")
            return
    print("Tarefa não encontrada")

while True:
    opcao = menu()
    if opcao == 1:
        adicionar_tarefa(lista_tarefas)
    elif opcao == 2:
        listar_tarefas(lista_tarefas)
    elif opcao == 3:
        marcar_concluida(lista_tarefas)
    elif opcao == 4:
        remover_tarefa(lista_tarefas)
    elif opcao == 5:
        print("Finalizando programa...")
        print("Até a próxima!")
        break
    else:
        print("Erro! Digite uma opção válida") 
           
    print("="*30)
    continuar = input("Desejar realizar outra tarefa no sistema?[S/N]: ")
    if continuar.upper().startswith('N'):
        print("Finalizando programa...")
        print("Até a próxima!")
        break
  