from base import *  # Importa todas as funções de movimento e controlo do módulo base

def run():  # Função principal de execução da missão 1
    largada("PESADO")  # Inicializa o giroscópio a 0° e aplica o perfil PESADO (Kp=31000, Kd=600, Vel=320, Acel=700)
    checar_bateria()
    andar(-32, velocidade=1000, aceleracao=1000)  # Anda 30 cm para trás, velocidade=1000, aceleração=1000
    #andar(7, velocidade=100, aceleracao=100)  # Anda 10 cm para a frente, velocidade=100, aceleração=100
    mover_garra_a(2300, velocidade=1000, aceleracao=1000, esperar=True)  # Mover garra A 2200 graus, velocidade=1000, aceleração=1000, sem esperar terminar
    #andar(-5, velocidade=700, aceleracao=500)  # Anda 9 cm para trás, velocidade=700, aceleração=500
    andar(12, velocidade=800, aceleracao=1000)
    mover_garra_a(-1000, velocidade=1000, aceleracao=1000, esperar=True)
    andar(37, velocidade=1000, aceleracao=1000)

if __name__ == "__main__":  # Executa a função run se o ficheiro for chamado diretamente
    run()  # Inicia a missão 1