from base import *

def run():
    largada("PESADO")
    mover_garra_b(-1900, velocidade=500, esperar=False)
    andar(35.5, velocidade=850, aceleracao=450)
    wait(550)
    andar(-50, velocidade=500)
if __name__ == "__main__":
    run()