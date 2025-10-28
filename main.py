'''
Projeto Ferramenta de Estudo

Autor: Caio Mendes

    Este modelo é apenas um protótipo e uma etapa inicial
para o desenvolvimento do projeto como um todo

'''

import json
from random import choice, shuffle

# Padroniza o nome do arquivo onde vai ocorrer a gravação e leitura dos dados
nome_arquivo = "arquivo.json"

# Primeiro tentamos abrir o arquivo JSON onde estão os dados
try:
    with open(nome_arquivo, "r") as file:
        dado = json.loads(file.read()) # Se o arquivo existe, as informações vão para a variável 'dado'

except:
    # A variável Dado é do tipo dicionário
    dado = {
        "questions" : [] # Uma lista de dicionários
    }

    with open(nome_arquivo, "w") as File:
        File.write(json.dumps(dado))

# Estrutura de repetição que representa o menu de opções
option = ""
while option != "0":
    print(" --- Menu Principal --- \n")
    print(" 0 - Sair")
    print(" 1 - Gravar nova questão")
    print(" 2 - Realizar teste: Exercício")

    option = str(input("Selecione uma opção >>> ")).strip()

    if option == "0": # Sair
        print("Finalizando o programa")

    elif option == "1": # Gravar nova questão

        # Receber do usuário a pergunta e a resposta
        pergunta = str(input("Digite a pergunta: ")).strip()
        resposta = str(input("Digite a resposta: ")).strip()

        # Cria o objeto dicionário com os campos de pergunta e resposta
        objeto = {
            "pergunta" : pergunta,
            "resposta" : resposta
        }

        # Adiciona este objeto na lista dado["question"]
        dado["questions"].append(objeto)

        # Sobrescreve as informações no arquivo
        with open(nome_arquivo, "w") as file:
            file.write(json.dumps(dado))

    elif option == "2": # Realizar teste: Exercício
        # Verificar se existe questões para treinar
        if len(dado["questions"]) > 0:
            # Selecione quantas questões serão realizadas

            # Gerar a tabela misturando as perguntas e respostas
            perguntas = []
            respostas = []
            ficha = []
            for c in range(0, len(dado["questions"])):
                perguntas.append(dado["questions"][c]["pergunta"])
                respostas.append(dado["questions"][c]["resposta"])
                ficha.append(0)

            shuffle(perguntas)
            shuffle(respostas)

            while True:
                for questoes in range(0, len(perguntas)):
                    print(f"Linha {questoes} - {perguntas[questoes]} \t {ficha[questoes]}-{respostas[questoes]}")

                # Perguntar as resposta: a correspondencia de pergunta e resposta
                linha = str(input("Número da linha: ")).strip()
                resposta = str(input("Número da resposta: ")).strip()

                if linha != "finalizar" and resposta != "finalizar":
                    ficha[int(linha)] = int(resposta)
                else:
                    break

            # Gerar o resultado de erros e acertos
            erro = 0
            acerto = 0

            # Percorrer toda a lista de perguntas
            for resultado in range(0, len(perguntas)):
                # Para cada item, encontrar elemento equivalente na lista dado["questions"]
                for gabarito in dado["questions"]:
                    # Se a pergunta na arquivo dado for igual a pergunta do numero do elemento
                    if gabarito["pergunta"] == perguntas[resultado]:

                        # Já sabemos a resposta, vamos percorrer as listas de respostas e ficha
                        for numero in range(0, len(respostas)):
                            # Se o número da linha da pergunta estiver no indice indicado na ficha
                            if resultado == ficha[numero]:
                                # Analisar se a linha da ficha, que também esta a resposta, esta correta
                                if gabarito["resposta"] == respostas[numero]:
                                    acerto += 1
                                else:
                                    erro += 1

            print(f"Houve {erro} erros e {acerto} acertos.")

        else:
            print("Não existe questões salvas no arquivo")
    