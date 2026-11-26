        if ano < 1950 or ano > 2100:
            print("Erro: informe um ano entre 1950 e 2100.")
            return

        nota = float(input("Nota (0 a 10): ").replace(",", "."))
        if nota < 0 or nota > 10:
            print("Erro: a nota deve estar entre 0 e 10.")
            return
    except ValueError:
        print("Erro: ano e nota devem ser valores numericos.")
        return

    novo_jogo = {
        "codigo": codigo,
        "titulo": titulo,
        "genero": genero,
        "ano": ano,
        "nota": nota
    }

    lista.append(novo_jogo)
    print("Jogo cadastrado com sucesso!")


def listar(lista):
    """Mostra todos os jogos cadastrados."""
    print("\n--- LISTA DE JOGOS ---")

    if len(lista) == 0:
        print("Nenhum jogo cadastrado.")
        return

    for jogo in lista:
        print("-" * 35)
        print("Codigo: ", jogo["codigo"])
        print("Titulo: ", jogo["titulo"])
        print("Genero: ", jogo["genero"])
        print("Ano:    ", jogo["ano"])
        print("Nota:   ", jogo["nota"], "/10")
    print("-" * 35)
    print("Total de jogos:", len(lista))


def buscar(lista):
    """Localiza um jogo pelo codigo ou pelo titulo."""
    print("\n--- BUSCAR JOGO ---")

    if len(lista) == 0:
        print("Nao ha jogos cadastrados para buscar.")
        return

    termo = input("Digite o codigo ou o titulo do jogo: ")
    indice, comparacoes = buscar_indice(lista, termo)

    if indice != -1:
        print("\nJogo encontrado:")
        jogo = lista[indice]
        print("Codigo:", jogo["codigo"])
        print("Titulo:", jogo["titulo"])
        print("Genero:", jogo["genero"])
        print("Ano:", jogo["ano"])
        print("Nota:", jogo["nota"], "/10")
    else:
        print("Jogo nao encontrado.")

    print("Comparacoes realizadas:", comparacoes)


def remover(lista):
    """Remove um jogo encontrado pelo codigo ou pelo titulo."""
    print("\n--- REMOVER JOGO ---")

    if len(lista) == 0:
        print("Nao ha jogos cadastrados para remover.")
        return

    termo = input("Digite o codigo ou o titulo do jogo que deseja remover: ")
    indice, comparacoes = buscar_indice(lista, termo)

    if indice != -1:
        jogo_removido = lista.pop(indice)
        print("Jogo removido:", jogo_removido["titulo"])
    else:
        print("Jogo nao encontrado. Nada foi removido.")

    print("Comparacoes realizadas:", comparacoes)


# O while mantem o menu funcionando ate a escolha da opcao 5.
def main():
    while True:
        exibir_menu()
        opcao = input("Escolha uma opcao: ").strip()

        if opcao == "1":
            cadastrar(jogos)
        elif opcao == "2":
            listar(jogos)
        elif opcao == "3":
            buscar(jogos)
        elif opcao == "4":
            remover(jogos)
        elif opcao == "5":
            print("Obrigado por utilizar o Catalogo de Jogos. Ate mais!")
            break
        else:
            print("Opcao invalida. Digite um numero de 1 a 5.")


# Inicia o programa.
if __name__ == "__main__":
    main()
