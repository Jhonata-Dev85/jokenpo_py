✊✋✌️ Jokenpoy em Python

Um jogo clássico de Pedra, Papel e Tesoura (Jokenpoy) desenvolvido em Python para ser executado diretamente no terminal. O programa permite jogar várias rodadas seguidas contra o computador, exibindo as escolhas e o resultado de cada partida na linha de comando.

📋 Sobre o Projeto

Este projeto coloca em prática conceitos essenciais da linguagem Python, como:

Estruturas de repetição (while True): Permite que o jogador dispute várias partidas continuamente até decidir encerrar.

Entrada e tratamento de dados: Uso de input(), .lower() e .strip() para garantir que a entrada do usuário seja lida corretamente, mesmo com espaços extras ou letras maiúsculas.

Validação de entrada: Verifica se a opção digitada é válida antes de continuar a rodada.

Aleatoriedade: Uso da função random.choice() da biblioteca nativa random para simular a jogada do computador.

Estruturas condicionais (if, elif, else): Lógica para comparar as escolhas e determinar o vencedor.

🎮 Como Funciona

Ao executar o script, o jogo exibe uma mensagem de boas-vindas e solicita a sua jogada.

Você deve digitar pedra, papel ou tesoura (ou sair para encerrar o programa).

Caso digite algo diferente das opções válidas, o jogo avisa e pede uma nova entrada.

O computador escolhe uma opção aleatoriamente.

O terminal mostra a escolha de ambos e declara o vencedor da rodada:

Pedra ganha da Tesoura.

Papel ganha da Pedra.

Tesoura ganha do Papel.

Escolhas iguais resultam em Empate.

Uma nova rodada começa automaticamente até você digitar sair.
