import json
import operator

def carregar_arquivo():
   conteudo = []
   try:
      with open("/home/gabriel/Documentos/Projetos/Agenda/agenda.json", "r") as arquivo:
         conteudo = json.load(arquivo)
   except Exception:
     print("Arquivo não encontrado!")
   return conteudo

agenda = carregar_arquivo()

def menu():
   controle = 1
   while controle > 0:
      print("\n                                          *** MENU ***")
      menu = input("1 - Adicionar contato, 2 - Listar contatos, 3 - Buscar contato, 4 - Remover contato, 5 - Editar contato, 6 - Ordenar contatos por nome, 7 - Sair: \n")
      while menu < "1" or menu > "7":
         print("Opção inválida!")
         menu = input("1 - Adicionar contato, 2 - Listar contatos, 3 - Buscar contato, 4 - Remover contato, 5 - Editar contato, 6 - Ordenar contatos por nome, 7 - Sair: \n")
      if menu == "1":
         adiciona_contato(agenda)
         salva_arquivo(agenda)
      if menu == "2":
         lista_contatos(agenda)
      if menu == "3":
         busca_contato(agenda)
      if menu == "4":
         remove_contato(agenda)
         salva_arquivo(agenda)
      if menu == "5":
         edita_contato(agenda)
         salva_arquivo(agenda)
      if menu == "6":
         ordena_contato(agenda)
         salva_arquivo(agenda)
      if menu == "7":
         print("\nEncerrando o programa...")
         controle = 0

def adiciona_contato(agenda):
   novo_contato = {}
   nome = input("\nDigite seu nome: ")
   for contato in agenda:
      if contato["nome"].lower() == nome.lower():
         print("Contato já existe! Por favor adicione apenas novos contatos")
         return
   novo_contato["nome"] = nome.lower()
   telefone = input("\nDigite seu número de telefone: ")
   novo_contato["telefone"] = telefone
   agenda.append(novo_contato)
   print("\nContato adicionado\n")
   return agenda

def salva_arquivo(agenda):
   with open("/home/gabriel/Documentos/Projetos/Agenda/agenda.json", "w") as arquivo1:
      json.dump(agenda, arquivo1)

def lista_contatos(agenda):
   if len(agenda) == 0:
      print("\nNenhum contato salvo na agenda. Adicione pelo menos um antes de listar.\n")
   else:
      for item in agenda:
         print(f"Nome: {item.get('nome')} - Telefone: {item.get('telefone')}")

def busca_contato(agenda):
   encontrou = False
   busca_nome = input("\nDigite o nome do contato que deseja encontrar: ")
   for contato in agenda:
      if busca_nome.lower() in contato["nome"].lower():
         encontrou = True
         print(f"Nome: {contato.get('nome')} - Telefone: {contato.get('telefone')}")
   if encontrou == False:
      print("\nContato não encontrado.")

def remove_contato(agenda):
   encontrou = False
   busca_nome = input("\nDigite o nome do contato que deseja remover: \n ")
   for contato in agenda:
      if busca_nome.lower() in contato["nome"].lower():
         encontrou = True
         print(f"Nome: {contato.get('nome')} - Telefone: {contato.get('telefone')}")
         deletar = contato
   if encontrou == False:
      print("\nContato não encontrado.")
   else:
      confirma_rm = input("\nTem certeza que deseja remover esse contato? (S ou N) \n")
      if confirma_rm.lower() == "s":
         agenda.remove(deletar)  # pyright: ignore[reportPossiblyUnboundVariable]
         print("Contato removido.")
      else:
         print("Contato mantido.")

def edita_contato(agenda):
   encontrou = False
   busca_nome = input("\nDigite o nome do contato que deseja editar:\n")
   for contato in agenda:
      if busca_nome.lower() in contato["nome"].lower():
         encontrou = True
         print(f"Nome: {contato.get('nome')} - Telefone: {contato.get('telefone')}")
         editar_opcao = input("\nDigite o que deseja editar (N = Nome ou T = Telefone):\n")
         if editar_opcao.lower() == "n" or editar_opcao.lower() == "t":
               if editar_opcao.lower() == "n":
                  novo_nome = input("\nDigite o novo nome do contato:\n")
                  contato["nome"] = novo_nome
               elif editar_opcao.lower() == "t":
                  novo_telefone = input("\nDigite o novo telefone do contato: \n")
                  contato["telefone"] = novo_telefone
         else:
               print("\nOpção inválida, tente outra vez...")

def ordena_contato(agenda):
   if len(agenda) == 0:
      print("\nNenhum contato salvo na agenda. Adicione pelo menos um antes de ordenar por nome.\n")
   else:
      agenda.sort(key=operator.itemgetter('nome'))
      print("\nContatos ordenados por nomes:")
      for item in agenda:
         print(f"Nome: {item.get('nome')} - Telefone: {item.get('telefone')}")

menu()
