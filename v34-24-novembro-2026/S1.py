from base import *  # Importa todas as funções de movimento e controlo do módulo base

def run():  # Função principal de execução da missão 7
    largada("PESADO")  # Inicializa o giroscópio a 0° e aplica o perfil PESADO
    checar_bateria()
    andar(-44, velocidade=1000, aceleracao=800)
    girar_relativo(5, velocidade=500)  # Gira 5 graus para a direita (relativo), velocidade=1000)
    mover_garra_a(-1900, velocidade=900) # esperar=False)  # Mover garra A -1500 graus, velocidade=1000
    girar_relativo(-7.5, velocidade=100)  # Gira 5 graus para a esquerda (relativo), velocidade=1000
    mover_garra_a(-200, velocidade=1000, esperar=False)
    andar(-22, velocidade=700, aceleracao=500)  # Anda 30 cm para trás, velocidade=700, aceleração=500
    girar_relativo(74, velocidade=100)  # Gira 74 graus para a direita (relativo), velocidade=100
    andar(-39, velocidade=700, aceleracao=500)  # Anda 35 cm para trás, velocidade=700, aceleração=500
    girar_relativo(36, velocidade=500)  # Gira 35 graus para a direita (relativo), velocidade=500
    andar(-24, velocidade=90, aceleracao=50)  # Anda 24 cm para trás, velocidade=300, aceleração=100
    andar(15, velocidade=300, aceleracao=400)  # Anda 15 cm para frente, velocidade=400, aceleração=300
    girar_relativo(48, velocidade=300)
    andar(-46, velocidade=700, aceleracao=500)
    girar_relativo(129, velocidade=100)
    andar(20, velocidade=700)
    mover_garra_b(2000, velocidade=1000, aceleracao=1000, esperar=False)
    andar(-6, velocidade=17)
    girar_relativo(35, velocidade=1000)
    mover_garra_b(-2000, velocidade=2000, aceleracao=1000, esperar=False)
    girar_relativo(-35, velocidade=1000)
    andar(-21.5, velocidade=1000)
    girar_relativo(-56.7, velocidade=1000)
    andar(25, velocidade=1000)
    andar(-23, velocidade=567)
    andar(6.5, velocidade=1000, aceleracao=1000)
    andar(-80, velocidade=1000, aceleracao=1000)

if __name__ == "__main__":  # Executa a função run se o ficheiro for chamado diretamente
    run()  # Inicia a missão 7