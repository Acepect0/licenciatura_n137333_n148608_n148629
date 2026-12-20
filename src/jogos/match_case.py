# from adivinha_o_numero import adivinha_o_numero
# from jogos.pedra_papel_tesoura import pedra_papel_tesoura
from src.jogos import jogo_da_forca
from src.estatisticas.historico import guardar_partida
from menu.funcoes_visuais import ecra_cheio
from src.menu.funcoes_visuais import esperar, tela
from src.menu.manutencao import em_manutencao
from src.menu.barra_transicao_bem_sucedida import ecra_barra_suc
from src.menu.barra_transicao_mal_sucedida import ecra_barra_mal

def match_case(opcao, jogador):
    match opcao:
        case 1:
            ecra_barra_mal()
            em_manutencao()
            # adivinha_o_numero()
        case 2:
            ecra_barra_mal()
            em_manutencao()
            # pedra_papel_tesoura()
        case 3:
            ecra_barra_suc()
            jogo_da_forca.ecra_inicial()

            while True:

                #Executa o jogo e recebe a pontuação
                pontuacao = jogo_da_forca.jogar()

                #Guarda a partida no histórico
                guardar_partida(jogador, jogo_da_forca.nome_do_jogo(), pontuacao)

                #Verifica se o jogador pretende jogar novamente
                if not jogo_da_forca.jogar_novamente():
                    break
        case 0:
            print("Voltando ao ecrã inicial..")
