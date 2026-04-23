sair_programa = "n"

while sair_programa != "s":
    print("----- NOVO USUÁRIO -----")
    nome = input("Digite seu nome: ")

    calorias_total = 0
    tempo_total = 0
    imc_usuario = 0
    agua_usuario = 0

    sair_usuario = "n"

    while sair_usuario != "s":
        print(f"--- MENU ---")
        print("1. Calcular IMC")
        print("2. Meta de hidratação")
        print("3. Registrar treino")
        print("4. Verificar meta diária (tempo)")
        print("5. Resumo do dia")
        print("6. Sair ")

        opcao = input("Escolha: ")

        if opcao == "1":
            peso = float(input("Peso (kg): "))
            altura = float(input("Altura (m): "))

            imc_usuario = peso / (altura * altura)

            if imc_usuario < 18.5:
                classificacao = "Abaixo do peso"
            else:
                if imc_usuario < 25:
                    classificacao = "Peso normal"
                else:
                    if imc_usuario < 30:
                        classificacao = "Sobrepeso"
                    else:
                        classificacao = "Obesidade"

            print("IMC:", round(imc_usuario, 2))
            print("Classificação:", classificacao)

        else:
            if opcao == "2":
                peso = float(input("Peso (kg): "))
                agua_usuario = (peso * 35) / 1000
                print("Meta de água:", round(agua_usuario, 2), "litros")

            else:
                if opcao == "3":
                    tempo = int(input("Tempo de treino (min): "))
                    intensidade = input("Intensidade (leve/moderada/alta): ")

                    if intensidade == "leve":
                        calorias = tempo * 2
                    else:
                        if intensidade == "moderada":
                            calorias = tempo * 5
                        else:
                            if intensidade == "alta":
                                calorias = tempo * 10
                            else:
                                calorias = 0

                    calorias_total = calorias_total + calorias
                    tempo_total = tempo_total + tempo

                    print("Calorias:", calorias)
                    print("Tempo total:", tempo_total)

                else:
                    if opcao == "4":
                        meta = int(input("Meta de tempo diário (min): "))

                        if tempo_total >= meta:
                            print("Meta atingida!")
                        else:
                            print("Meta NÃO atingida.")

                    else:
                        if opcao == "5":
                            print("----- RESUMO -----")
                            print("Usuário:", nome)

                            if imc_usuario != 0:
                                print("IMC:", round(imc_usuario, 2))
                            else:
                                print("IMC: não calculado")

                            if agua_usuario != 0:
                                print("Água:", round(agua_usuario, 2), "L")
                            else:
                                print("Água: não calculada")

                            print("Tempo total:", tempo_total)
                            print("Calorias:", calorias_total)

                        else:
                            if opcao == "6":
                                sair_usuario = input("Deseja sair do programa? (s/n): ")
                                if sair_usuario == "s":
                                    sair_programa = "s"

                            else:
                                print("Opção inválida!")