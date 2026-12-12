from base import *

def run():
    largada("RETORNO")
    
    # Correção: passar o terceiro argumento corretamente pelo nome (roda_frente="DIR")
    pivot(38.9, velocidade=500, roda_frente="ESQ")
    
    mover_garra_b(-1900, velocidade=367, esperar=False)
    andar(46, velocidade=850, aceleracao=450)
    wait(550)
    andar(-50, velocidade=500)

if __name__ == "__main__":
    run()