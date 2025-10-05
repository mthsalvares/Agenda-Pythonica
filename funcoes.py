def adicionaContato(agenda):

    count = len(agenda)
    print('\n## Adicione as informações do seu novo contato! ##')
    nome = input('Nome: ')
    telefone = int(input('Telefone: '))
    email = input('Email: ')
    favoritar = input('Marcar como Favorito? S/N: ')

    if favoritar.upper() == 'S':
        favorito = True
    elif favoritar.upper() == 'N':
        favorito = False
    else:
        print('Opção inválida, salvando contato como NÃO favorito!')
        favorito = False

    agenda[count] = {
        'Nome' : nome,
        'Telefone' : telefone,
        'Email' : email,
        'Favorito' : favorito
    }

def visualizaContatos(agenda):
    print("\n#########################################################\n")

    for contato in agenda:
        print(f'#### Contato {contato} ####')
        print(f'Nome:  {agenda[contato]["Nome"]}')
        print(f'Telefone: {agenda[contato]["Telefone"]}')
        print(f'Email:  {agenda[contato]["Email"]}')

        if agenda[contato]['Favorito'] == False:
            print(f'Favorito: NÃO\n')
        else:
            print(f'Favorito: SIM\n')

def editaContato(agenda):
    print('### Editor de Contatos ###')

    escolhido = input('Digite o nome do contato que deseja editar: ')

    print(f'Você está editando o contato: {escolhido}')

    print('Qual informação você deseja editar?')

    print('1 - Nome')
    print('2 - Telefone')
    print('3 - Email')

    opcao = int(input('Digite a informação desejada: '))

    for contato in agenda:
        if agenda[contato]['Nome'].upper() == escolhido.upper():
            match opcao:
                case 1:
                    novaInfo = input('Digite o novo NOME para o contato: ')
                    agenda[contato]['Nome'] = novaInfo
                    break
                case 2:
                    novaInfo = input('Digite o novo TELEFONE para o contato: ')
                    agenda[contato]['Telefone'] = novaInfo   
                    break         
                case 3:
                    novaInfo = input('Digite o novo EMAIL para o contato: ')
                    agenda[contato]['Email'] = novaInfo
                    break
    
    print("Contato Atualizado!")

def marcacaoFavorito(agenda):
    print('Selecione um contato: ')

    for contato in agenda:
        print(agenda[contato]["Nome"])
        
    escolhido = input('Digite o nome do contato escolhido: ')

    for contato in agenda:
        if agenda[contato]["Nome"].upper() == escolhido.upper():
            if agenda[contato]["Favorito"] == True:
                print(f'O contato {agenda[contato]["Nome"]} esta marcado como FAVORITO')
                escolhaFavorito = input('Deseja DESFAVORITA-LO? S/N: ')

                if escolhaFavorito == 'S':
                    agenda[contato]["Favorito"] = False
                    print(f'O contato {agenda[contato]["Nome"]} deixou de ser marcado como FAVORITO')
                else:
                    print(f'O contato {agenda[contato]["Nome"]} continuará como FAVORITO')
            else:
                print(f'O contato {agenda[contato]["Nome"]} esta marcado como NÃO FAVORITO')
                escolhaFavorito = input('Deseja FAVORITA-LO? S/N: ')
                if escolhaFavorito == 'S':
                    agenda[contato]["Favorito"] = True
                    print(f'O contato {agenda[contato]["Nome"]} tornou-se FAVORITO')
                else:
                    print(f'O contato {agenda[contato]["Nome"]} continuará como NÃO FAVORITO')
    
def listaFavorito(agenda):
    print("\n#########################################################\n")

    for contato in agenda:

        if agenda[contato]["Favorito"] == True:
            print(f'#### Contato {contato} ####')
            print(f'Nome:  {agenda[contato]["Nome"]}')
            print(f'Telefone: {agenda[contato]["Telefone"]}')
            print(f'Email:  {agenda[contato]["Email"]}')

            if agenda[contato]['Favorito'] == False:
                print(f'Favorito: NÃO\n')
            else:
                print(f'Favorito: SIM\n')

def deletaContato(agenda):
    print("\n#########################################################\n")

    print('Selecione um contato para deleta-lo')

    for contato in agenda:
        print(agenda[contato]["Nome"])
        
    escolhido = input('Digite o nome do contato que deseja deletar: ')

    for contato in agenda:
        if agenda[contato]["Nome"].upper() == escolhido.upper():
            contatoEscolhido = contato
            print(f'Deletando o contato: {agenda[contato]["Nome"]}')
            break
    del agenda[contatoEscolhido]
    print("Contato deletado com sucesso!")
