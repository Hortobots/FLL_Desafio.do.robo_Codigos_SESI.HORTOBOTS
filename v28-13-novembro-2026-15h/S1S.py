from base import *

def run():
    largada("PESADO")
    mover_garra_b(-2200, velocidade=650, aceleracao=300, esperar=False)
    girar_relativo(7, velocidade=400)
    andar(30, velocidade=700, aceleracao=400)
    wait(3000)
    andar(-15, velocidade=1000)

    
if __name__ == "__main__":
    run()
