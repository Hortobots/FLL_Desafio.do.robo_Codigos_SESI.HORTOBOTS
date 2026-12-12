from base import *  # Importa todas as funções de movimento e controlo do módulo base
from pybricks.tools import wait  # Importa a função de espera do Pybricks

def run():  # Função principal de execução da rotina de saída 7
    largada("RETORNO")  # Inicializa o giroscópio a 0° e aplica o perfil PESADO
    checar_bateria()
    andar(25.5, velocidade=1000, aceleracao=1000)
    andar(-55.5, velocidade=1000, aceleracao=1000)

if __name__ == "__main__":  # Executa a função run se o ficheiro for chamado diretamente
    run()  # Inicia a rotina de saída 7