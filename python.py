alunos = []
sair_sistema = False

def cadastrar_aluno():
  global sair_sistema
  while True:
      cadastro_aluno = input("Digite (sim) para cadastrar um aluno, (especifico) para verificar as informações de um aluno especifico ou sair para (SAIR): \n")
      if cadastro_aluno.lower() == "sim":
        nome_aluno = input("Informe o nome do aluno: \n")
      elif cadastro_aluno.lower() == "sair":
        print("Obrigado pela utilização de nosso sistema!\nSaindo...")
        sair_sistema = True
        return
      elif cadastro_aluno.lower() == "especifico":
        print("Carregando...\n")
        break
      else:
        print("Resposta inválida, tente novamente! \n")
        continue
      nota1 = float(input("Informe a primeira nota: "))
      if nota1 <0 or nota1 > 10:
        print("Valor de nota inválido, as notas devem possuir o valor entre 0 e 10!\n")
        continue
      nota2 = float(input("Informe a segunda nota: "))
      if nota2 <0 or nota2 >10:
        print("Valor de nota inválido! As notas devem possuir o valor entre 0 e 10. Tente novamente!\n")
        continue
      alunos.append({"Nome": nome_aluno, "nota1": nota1, "nota2": nota2})
      print("Aluno cadastrado!\n")


def retornar_media():
  for m in alunos:
    primeira_nota = (m['nota1'])
    segunda_nota = (m['nota2'])
    soma_nota = primeira_nota + segunda_nota
    media = soma_nota / 2
    m['Media'] = media


def situacao_aluno():
  for e in alunos:
    if (e['Media']>=7):
      e['Situação:'] = "Aprovado"
    elif (e['Media']>=5):
      e['Situação:'] = "Recuperação"
    else:
      e['Situação:'] = "Reprovado"

def resultado_aluno():
  if not alunos:
    print("Ainda não possui alunos cadastrados!")
    return
  verificacao_aluno = input("Você deseja verificar as informações de algum aluno em especifico? Caso sim, digite(sim), caso contrário, digite (sair): \n").lower()
  while True:
    if verificacao_aluno == "sim":
      while True:
        nome_do_aluno = input("Informe o nome do aluno que você deseja consultar, ou (completa), para mostrar a lista completa: \n")
        encontrado = False
        for a in alunos:
          if nome_do_aluno == a['Nome']:
            encontrado = True
            print("Segue as informações do aluno: \n", a)
            break
          elif nome_do_aluno == "completa":
            for l in alunos:
              print(l)
            encontrado = True
            break
        if not encontrado:
          print("Aluno não encontrado!")
        while True:
          nova_consulta = input("Deseja realizar uma nova consulta? caso queira, digite (sim), caso não, digite (sair): \n").lower()
          if nova_consulta == "sim":
              break
          elif nova_consulta == "sair":
            print("Saindo...")
            return
          else:
            print("Opção inválida!\nDigite (sim) ou (sair):")
    elif verificacao_aluno == "sair":
      print("Saindo...")
      break
    else:
      print("Não entendi o que você quis dizer, tente novamente: \n")
      verificacao_aluno = input("Digite (sim) ou (sair): \n").lower()


cadastrar_aluno()
if not sair_sistema:
  retornar_media()
  situacao_aluno()
  resultado_aluno()