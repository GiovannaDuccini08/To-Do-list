#───────────────────────────────────────────
# Lista de tarefas 
#───────────────────────────────────────────
# Menu
def menuzin(): 
    
# Exibe o menu
    print('\n' + '. ݁₊ ⊹ . ݁ ⟡ ݁ . ⊹ ₊ ݁.' * 2)
    print('────୨ৎ────TO-DO LIST────୨ৎ────')
    print('. ݁₊ ⊹ . ݁ ⟡ ݁ . ⊹ ₊ ݁.' * 2)
    print('1 ┆ Adicionar Tarefa')
    print('2 ┆ Listar Tarefas')
    print('3 ┆ Concluir Tarefa')
    print('4 ┆ Remover Tarefa')
    print('5 ┆ Sair')
    print('. ݁₊ ⊹ . ݁ ⟡ ݁ . ⊹ ₊ ݁.' * 2)
    
#───────────────────────────────────────────
# Opção de adicionar tarefas
#───────────────────────────────────────────
def adicionar_tarefa(lista):
    
    tarefa = input('₊⊹ Digite a nova tarefa: ').strip()
    
# Se a lista não está vazia, cria um dicionario com texto e status
    if tarefa:
        lista.append({'texto': tarefa, 'feito': False})
        print('Tarefa adicionada com sucesso! >⩊<')
        
# Caso a pessoa só dar enter       
    else:
        print('⚠︎ Você não digitou nada!')
        
#───────────────────────────────────────────
# Opção de listar as tarefas
#───────────────────────────────────────────
def listar_tarefas(lista):
    
 # Exibe todas as tarefas
    print('\n˗ˏˋ ★ ˎˊ˗ Suas Tarefas:')
    
# Caso não tenha nada na lista 
    if not lista:
        print(' (Nenhuma tarefa ainda...)')
        return
    
# Exibe as tarefas enumeradas  
    for i, tarefa in enumerate(lista, 1): 
        status = '✔' if tarefa['feito'] else '✎🗒'
        print(f' {i}. {status} {tarefa["texto"]}')
        
#───────────────────────────────────────────
# Opção de marcar uma tarefa como concluída
#───────────────────────────────────────────
def concluir_tarefa(lista):
    listar_tarefas(lista) # Exibe a lista
    
    if not lista:
        return
    try:
# Pergunta o número da tarefa
        num = int(input('\n૮ ․ ․ ྀིაQual tarefa deseja marcar como concluída? '))
        
#Marca como feita
        tarefa = lista[num - 1]
        tarefa['feito'] = True
        
        print('Tarefa concluída! Parabéns!૮꒰ ˶• ༝ •˶꒱ა ♡')
        
# Se o número for inválido
    except (ValueError, IndexError):
        print('⚠︎ Número inválido!')
        
#───────────────────────────────────────────
# Opção de remover uma tarefa da lista
#───────────────────────────────────────────
def remover_tarefa(lista):
    listar_tarefas(lista) # Exibe a lista
    
    if not lista:
        return
    try:
# Número da tarefa
        num= int(input('\nQual tarefa deseja remover?🗒 '))
        
# Remove e guarda o texto
        removida = lista.pop(num - 1)
        print(f'Tarefa "{removida["texto"]}" removida!')
        
# Se o número for inválido
    except (ValueError, IndexError):
        print('⚠︎ Número inválido!')
        
#───────────────────────────────────────────
# Função principal
#───────────────────────────────────────────
def principal():
    tarefas = [] # Lista onde armazena as tarefas
    
    while True:
        menuzin() #Exibe o menu
        
# Exibe as tarefas abaixo do menu
        print("\n˗ˏˋ ★ ˎˊ˗ Tarefas atuais:")
        listar_tarefas(tarefas) 
        print()
        opcao = input('Escolha uma opção: ').strip()
        print()

# Opções que o usuarío vai escolher (definidas nas funções acima)
        opcao == '1' and adicionar_tarefa(tarefas)
        opcao == '2' and listar_tarefas(tarefas)
        opcao == '3' and concluir_tarefa(tarefas)
        opcao == '4' and remover_tarefa(tarefas)
        
        if opcao == '5': # Encerrar 
            print('Até mais! Sua lista te espera depois ദ്ദി(˵ •̀ ᴗ - ˵ ) ✧')
            break
        
# Mensagem de confirmação
        print('૮₍ ´ ꒳ `₎ა Tudo certinho! Continue!' if opcao in '1234' else '⚠︎ Opção inválida!')
        
# Uma pausa entre as opções
        input("\nPressione Enter para continuar...")

# Chama a função principal
principal()
    
    


