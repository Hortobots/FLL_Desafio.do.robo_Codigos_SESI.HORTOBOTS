from pybricks.tools import hub_menu, StopWatch
from pybricks.parameters import Color
from base import hub

# Importa os módulos de missão correspondentes
import S1, S2, S3, S4, S5, S6

# Sequência de strings exibida no menu do Hub
SEQUENCIA = ["1", "2", "3", "4", "5", "6"]

# Dicionário associando a tecla do menu à respetiva função run()
MISSOES = {
    "1": S1.run,
    "2": S2.run,
    "3": S3.run,
    "4": S4.run,
    "5": S5.run,
    "6": S6.run
}

posicao = 0
cronometro = StopWatch()

while True:
    hub.light.on(Color.BLUE)
    
    # Organiza a ordem do menu com base na última missão executada
    ordem_menu = SEQUENCIA[posicao:] + SEQUENCIA[:posicao]
    
    # Exibe o menu no Hub (garantindo que todos os elementos são strings válidas)
    escolha = hub_menu(*ordem_menu)
    
    if escolha in MISSOES:
        print(f"\n[SLOT {escolha}] Executando...")
        cronometro.reset()
        
        try:
            hub.light.on(Color.GREEN)
            MISSOES[escolha]()  # Executa a missão escolhida
            
            tempo = cronometro.time() / 1000.0
            print(f"[OK] Slot {escolha} em {tempo:.2f}s")
            hub.speaker.beep(frequency=600, duration=150)
            
            # Avança o ponteiro para a próxima missão na sequência
            posicao = (SEQUENCIA.index(escolha) + 1) % len(SEQUENCIA)
            
        except Exception as e:
            hub.light.on(Color.RED)
            hub.speaker.beep(frequency=200, duration=800)
            print(f"[ERRO SLOT {escolha}]:", e)