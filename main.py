import time
import funcoes

agenda = { 
    
}

loop = True
print('#### Agenda Pythônica ####\n')

while loop == True:
    print('## Menu de Opções ##')
    print('1 - Adicionar contato')
    print('2 - Visualizar contatos')
    print('3 - Editar contato')
    print('4 - Marcar/Desmarcar como Favorito')
    print('5 - Visualizar Favoritos')
    print('6 - Apagar contato')
    print('7 - Sair')

    opcao = int(input('\nDigite a opção desejada: '))
    
    match opcao:
        case 1:
            funcoes.adicionaContato(agenda)
        case 2:
            funcoes.visualizaContatos(agenda)
        case 3:
            funcoes.editaContato(agenda)
        case 4:
            funcoes.marcacaoFavorito(agenda)
        case 5:
            funcoes.listaFavorito(agenda)
        case 6:
            funcoes.deletaContato(agenda)
        case 7:
            print('\n## Finalizando Agenda Pythônica ##\n')
            loop = False
    print("\n#########################################################\n")
    time.sleep(2)
