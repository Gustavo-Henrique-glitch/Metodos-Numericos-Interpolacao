execucao = True
while execucao:
    print("Escolha uma opção:")
    print("Opção 1- Calcular um ponto usando o método de Lagrange.")
    print("Opção 2- Calcular um ponto usando o método das Diferenças Finitas.")
    print("Opcao 3- Encerrar programa.")
    print()
    
    escolha = int(input("Qual opcao deseja: "))
    
    def Lagrange_DiferencasFinitas(x):
        resultado = (
            (-173 / 240000000) * x**4 +
            (67849 / 12000000) * x**3 -
            (7982771 / 480000) * x**2 +
            (2608872437 / 120000) * x -
            (2131490013 / 200)
        )
        return resultado



    match escolha:
        case 1:
            while(True):
                print("Escolha um numero entre 1940 e 1980.")
                num=int(input("Qual o numero: "))
                if(num<1940 or num>1980):
                    print("Numero invalido.")
                    print("Tente novamente.")
                else:
                    break
            resultado=Lagrange_DiferencasFinitas(num)
            print("O ponto é {:.3f}".format(resultado))
            

        case 2:
            while(True):
                print("Escolha um numero entre 1940 e 1980.")
                num=int(input("Qual o numero: "))
                if(num<1940 or num>1980):
                    print("Numero invalido.")
                    print("Tente novamente.")
                else:
                    break
            resultado=Lagrange_DiferencasFinitas(num)
            print("O ponto é {:.3f}".format(resultado))

        case 3:
            print("Encerrando programa.")
            execucao = False
        case _:
            print("Opção inválida.")