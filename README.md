# Arcade: mini-jogos em Python

Projeto Final da Unidade Curricular de Fundamentos de Programação - DSA - 1ºAno

Aplicação de terminal (consola) que junta quatro mini-jogos numa plataforma comum, com perfis de jogador, histórico de partidas, estatísticas e rankings.

## Como executar

Só é preciso ter o Python 3 instalado. O projeto usa apenas a biblioteca padrão, por isso não há mais nada a instalar.

1. Abrir um terminal na pasta do projeto (a que contém `src/` e `data/`).
2. Executar:

```
python src/main.py
```

Em Mac ou Linux pode ser necessário usar `python3`.

## Como usar

1. Escolher um jogador existente ou criar um novo (nome com 3 a 20 caracteres).
2. No menu principal, escrever o número da opção: Jogos, Histórico, Estatísticas, Rankings, Perfil ou Mudar de jogador.
3. Em Jogos, escolher um jogo e depois jogar ou ver as instruções.
4. No fim da partida, o resultado é gravado e mostrado automaticamente.

Nos menus, a opção `0` serve para voltar ou sair. Também se pode sair com `Ctrl+C`: as partidas já terminadas ficam guardadas.

## Jogos

| Jogo | Objetivo | Pontuação | Para desistir |
|---|---|---|---|
| Adivinha o Número | Descobrir o número secreto em 10 tentativas | (10 - tentativas + 1) x 1, 2 ou 3, conforme a dificuldade | `S` ou `SAIR` |
| Pedra, Papel ou Tesoura | Chegar às 3 vitórias antes do computador | 10 por ronda ganha + 3 por empate, mesmo na derrota | `S` ou `SAIR` |
| Jogo da Forca | Descobrir a palavra antes de fazer 10 erros | 100 - 10 por erro + bónus de 0, 25 ou 50 | `0` |
| Wordle (jogo escolhido) | Descobrir a palavra de 5 letras em 6 tentativas | (6 - tentativas + 1) x 20 | `SAIR` |

Desistir vale sempre 0 pontos. Se for antes da primeira jogada, a partida é cancelada e não fica no histórico.

### Adivinha o Número
Há três dificuldades: Fácil (1 a 10), Médio (1 a 50) e Difícil (1 a 100). Depois de cada tentativa, o jogo diz se o número secreto é maior ou menor. Números repetidos não gastam tentativa.

### Jogo da Forca
Escreve-se uma letra de cada vez, ou `@palavra` para arriscar a palavra toda. Acertar ao arriscar dá um bónus; falhar termina a partida e deixa metade dos pontos. Os acentos são ignorados, mas o hífen tem de ser escrito ao arriscar.

### Wordle
Cada letra da tentativa recebe uma pista:

| No ecrã | Cor | Significado |
|---|---|---|
| `[A]` | Verde | A letra está no sítio certo |
| `(A)` | Amarelo | A letra existe, mas noutro sítio |
| ` A ` | Cinzento | A letra não existe na palavra (ou já não existe mais vezes) |

## Estrutura do projeto

```
├── data/
│   ├── jogadores.csv              Perfis dos jogadores
│   ├── partidas.csv               Histórico de partidas
│   ├── jogos.json                 Lista de jogos da plataforma
│   ├── jogodaforca_palavras.txt   Palavras da Forca
│   └── wordle_palavras.txt        Palavras do Wordle
└── src/
    ├── main.py                    Menus e programa principal
    ├── catalogo.py                Liga o jogos.json aos módulos dos jogos
    ├── jogador.py                 Classe Jogador e ficheiro de perfis
    ├── historico.py               Classe Partida e ficheiro de partidas
    ├── estatisticas.py            Resumo do jogador e rankings
    ├── func_util.py               Funções partilhadas (leitura, cores, ecrã, datas)
    └── jogos/
        ├── adivinha_o_numero/
        ├── pedra_papel_tesoura/
        ├── jogo_da_forca/
        └── wordle/
```

Para acrescentar palavras à Forca ou ao Wordle, basta escrever uma por linha no ficheiro `.txt` correspondente. No Wordle, só são usadas as que têm 5 letras.

## Como acrescentar um jogo

1. Criar uma pasta em `src/jogos/` com um ficheiro `__init__.py` vazio e o módulo do jogo.
2. No módulo, criar as três funções que todos os jogos têm:

| Função | O que devolve |
|---|---|
| `get_name()` | O nome do jogo |
| `get_instructions()` | O texto das instruções |
| `play()` | `(pontuacao, resultado, detalhes)`, ou `None` se a partida for cancelada |

3. Em `src/catalogo.py`, importar o módulo e acrescentá-lo a `MODULOS`.
4. Em `data/jogos.json`, acrescentar o jogo com os campos `id`, `nome`, `descricao` e `modulo`.

O resultado tem de ser `"Vitória"`, `"Derrota"` ou `"Desistência"`.

## Notas de edição

Para obter as alterações dos colegas (antes de começar a editar):

```
git pull
```

Para submeter alterações:

```
git add .
git commit -m "mensagem curta"
git push
```

## Autores

- Alexandre Rogado, nº137333
- Martim Soares, nº148608
- Rúben Gaspar, nº148629
