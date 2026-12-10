from base import *  # Importa todas as funções de movimento e controlo do módulo base
from pybricks.tools import wait  # Importa a função de espera do Pybricks

def run():  # Função principal de execução da rotina de saída 7
    largada("PESADO")  # Inicializa o giroscópio a 0° e aplica o perfil PESADO
    checar_bateria()
    andar(-76.5, velocidade=900, aceleracao=600)
    girar_relativo(-44, velocidade=500)
    andar(-11, velocidade=300)
    mover_garra_a(-5900, velocidade=1000, aceleracao=1000)
    #andar(1.7, velocidade=300, aceleracao=100)
    for _  in range(7):
        andar(-8, velocidade=1000, aceleracao=1000)
        andar(2, velocidade=1000, aceleracao=1000)
    wait(1000)
    andar(20, velocidade=1000)
    girar_relativo(-135, velocidade=1000)
    andar(-70, velocidade=1000)
    
    

if __name__ == "__main__":  # Executa a função run se o ficheiro for chamado diretamente
    run()  # Inicia a rotina de saída 7