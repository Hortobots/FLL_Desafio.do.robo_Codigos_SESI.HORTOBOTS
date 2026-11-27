from base import *  # Importa todas as funções de movimento e controlo do módulo base

def run():  # Função principal de execução da missão 7
    largada("PESADO")  # Inicializa o giroscópio a 0° e aplica o perfil PESADO
    checar_bateria()
    andar(-43, velocidade=1000, aceleracao=800)
    girar_relativo(5, velocidade=500)  # Gira 5 graus para a direita (relativo), velocidade=1000)
    mover_garra_a(-1600, velocidade=900) # esperar=False)  # Mover garra A -1500 graus, velocidade=1000
    girar_relativo(-7.5, velocidade=100)  # Gira 5 graus para a esquerda (relativo), velocidade=1000
    mover_garra_a(-200, velocidade=1000, esperar=False)
    andar(-23, velocidade=700, aceleracao=500)  # Anda 30 cm para trás, velocidade=700, aceleração=500
    girar_relativo(82, velocidade=100)  # Gira 74 graus para a direita (relativo), velocidade=100
    andar(-39, velocidade=700, aceleracao=500)  # Anda 35 cm para trás, velocidade=700, aceleração=500
    girar_relativo(29, velocidade=500)  # Gira 35 graus para a direita (relativo), velocidade=500
    andar(-24, velocidade=90, aceleracao=300)  # Formigas
    andar(15, velocidade=300, aceleracao=400)  # Anda 15 cm para frente, velocidade=400, aceleração=300
    girar_relativo(45, velocidade=300)
    andar(-46, velocidade=700, aceleracao=500)
    girar_relativo(129, velocidade=100)
    andar(-3, velocidade=1000)
    andar(23, velocidade=700)
    mover_garra_b(1700, velocidade=1000, aceleracao=1000, esperar=False) #Missao 13 aqui
    andar(-8, velocidade=17)
    girar_relativo(35, velocidade=1000)
    mover_garra_b(-1600, velocidade=2000, aceleracao=1000, esperar=False)
    girar_relativo(-35, velocidade=1000)
    andar(-20, velocidade=1000) #micelio
    girar_relativo(-55, velocidade=1000)
    andar(26, velocidade=1000)
    andar(-12, velocidade=567)
    andar(6.5, velocidade=1000, aceleracao=1000)
    andar(-80, velocidade=1000, aceleracao=1000)

if __name__ == "__main__":  # Executa a função run se o ficheiro for chamado diretamente
    run()  # Inicia a missão 7