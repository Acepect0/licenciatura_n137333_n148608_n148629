def get_instructions():
    return """
    ========================== INSTRUÇÃO DO ADIVINHA O NÚMERO ==========================

    OBJETIVO:
    Adivinhar o número escolhido pelo computador aleatóriamente.

    REGRAS:
    - Dependendo da dificuldade escolhida, o computador irá escolher um número denro do intervalo escolhido.
    - O jogador tenta adivinhar o número escolhido no menor número de tenativas possíveis.
    - A cada tentaiva, o computador dirá se o número é maior, menor ou igual ao escolhido.

    FORMA DE INTERAÇÃO:
    Utilizar o teclado para introduzir números dentro do intervalo escolhido.

    CONDIÇÃO DE VITÓRIA:
    Vence quem adivinhar o número secreto no menor número de tentativas possiveis

    CONDIÇÃO DE DERROTA:
    O jogador perde quando esgota as 10 tentativas dadas para adivinhar o número.

    PONTUAÇÃO:
    A pontuação depende do número de tentativas utilizadas, isto é, quanto menos tentativas utilizadas maior será a pontuação.
    """