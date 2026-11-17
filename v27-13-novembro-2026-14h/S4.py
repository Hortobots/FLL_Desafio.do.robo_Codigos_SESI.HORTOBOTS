from base import *

def run():
    largada("PESADO")
    checar_bateria()
    mover_garra_a(-1900, velocidade=400, esperar=False)
    andar(-41.75, velocidade=750, aceleracao=550)
    andar(50, velocidade=200)
    wait(1500)
if __name__ == "__main__":
    run()