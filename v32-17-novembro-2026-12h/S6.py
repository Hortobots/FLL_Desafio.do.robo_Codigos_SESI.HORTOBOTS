from base import *  # Importa todas as funções de movimento e controlo do módulo base

def run():  # Função principal de execução da missão 2
    largada("PESADO")  # Inicializa o giroscópio a 0° e aplica o perfil PESADO
    checar_bateria()
    andar(94, velocidade=1000, aceleracao=700)  # Anda 68 cm para a frente com a velocidade padrão do perfil
    mover_garra_b(2000, velocidade=1000, aceleracao=1000)
    #andar(2, velocidade=1000, aceleracao=1000)
    #mover_garra_b(5000, velocidade=1000, aceleracao=1000, esperar=False)
    #andar(7, velocidade=100, aceleracao=50)
    andar(-5, velocidade=1000)
    mover_garra_b(1000, velocidade=1000, aceleracao=1000)
    andar(10, velocidade=1000)
    mover_garra_b(1500, velocidade=1000, esperar=False)
    andar(5, velocidade=300)
    mover_garra_b(1500, velocidade=1000, esperar=False)
    andar(5, velocidade=300)
if __name__ == "__main__":  # Executa a função run se o ficheiro for chamado diretamente
    run()  # Inicia a missão 5