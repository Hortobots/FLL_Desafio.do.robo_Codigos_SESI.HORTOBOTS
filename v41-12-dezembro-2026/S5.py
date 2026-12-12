from base import *  # Importa todas as funções de movimento e controlo do módulo base
from pybricks.tools import wait  # Importa a função de espera do Pybricks

def run():  # Função principal de execução da rotina de saída 7
    largada("RETORNO")  # Inicializa o giroscópio a 0° e aplica o perfil PESADO
    checar_bateria()
    andar(-74.5, velocidade=850, aceleracao=600)
    girar_relativo(-40.5, velocidade=200)
    wait(100)
    andar(-12.2, velocidade=300)
    mover_garra_a(-5900, velocidade=1000, aceleracao=1000)
    andar(3.5, velocidade=1000)
    girar_relativo(2.5, velocidade=1000)
    andar(-2, velocidade=1000)
    for _  in range(7):
        andar(-6, velocidade=800, aceleracao=700)
        andar(1, velocidade=800, aceleracao=700)
    wait(100)
    andar(3, velocidade=1000, aceleracao=1000)
    girar_relativo(15, velocidade=300)
    andar(3)
    girar_relativo(-15)
    andar(9, velocidade=1000)
    girar_relativo(-135, velocidade=1000)
    andar(-70, velocidade=1000)
    
    

if __name__ == "__main__":  # Executa a função run se o ficheiro for chamado diretamente
    run()  # Inicia a rotina de saída 7