import random
def jogar_jokenpoy():
 opcoes =["pedra", "papel", "tesoura"]

 print("="*35)
 print("VAMOS JOGAR JOKENPOY")
 print("="*35)

 while True:
     #escolha
    escolha_usuario = input ("\nEscolha(pedra,papel,tesoura) ou 'sair' para encerrar:").lower().strip()
     
    if escolha_usuario =='sair':
      print ("\nObrigado por jogar!")
      break
     
    if escolha_usuario not in opcoes:
         print("Opção invalida!Escolha apenas: pedra,papel ou tesoura")
         continue 
 
         #Escolha do computador 
    escolha_computador = random.choice(opcoes)
 
    print(f"\nVocê escolheu :{escolha_usuario.capitalize()}")
    print(f"\nO computador escolheu:{escolha_computador.capitalize()}")
    
    #Determinar o vencedor
    if escolha_usuario == escolha_computador:
      print("Empate")
    elif (
        (escolha_usuario == 'pedra' and escolha_computador =='tesoura')or
        (escolha_usuario == 'papel' and escolha_computador == 'pedra')or
        (escolha_usuario == 'tesoura' and escolha_computador == 'papel')
    ):
     
     print("Parabéns você ganhou!")
    else :
     print("O computador ganhou!")
    print("-"*35)
if_name_="__main__"
jogar_jokenpoy()
