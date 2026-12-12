from pybricks.hubs import PrimeHub  # Importa a classe do Hub principal da LEGO Pybricks
from pybricks.pupdevices import Motor  # Importa a classe de controlo de Motores
from pybricks.parameters import Port, Direction, Color, Stop  # Importa os parâmetros de portas, direções, cores e paragens
from pybricks.robotics import DriveBase  # Importa a base de tração para robôs de duas rodas
from pybricks.tools import wait, StopWatch  # Importa o temporizador e a função de pausa


class RoboMundial:  # Declaração da classe principal que gere todo o robô
    def __init__(self):  # Método construtor para inicializar as variáveis e hardware
        self.hub = PrimeHub()  # Cria a instância do Hub central do robô
        self.tracao_ok = False  # Estado inicial da tração definido como desativado
        self.garra_a = None  # Inicializa a variável da Garra A como nula
        self.garra_b = None  # Inicializa a variável da Garra B como nula
        self.cronometro = StopWatch()  # Cria o temporizador automático para cronometrar a missão

        # Dicionário com os perfis de competição definindo PID (kp, ki, kd), velocidade (vel) e aceleração (acel)
        self.PERFIS = {
            "LEVE":     {"kp": 45,   "ki": 0.375, "kd": 1.0,  "vel": 450, "acel": 800},
            "VELOZ":    {"kp": 20,   "ki": 0.3,   "kd": 1.5,  "vel": 700, "acel": 850},
            "RETORNO":  {"kp": 30,   "ki": 0.1,   "kd": 0.5,  "vel": 850, "acel": 800},
            "PRECISAO": {"kp": 55,   "ki": 0.375, "kd": 1.25, "vel": 300, "acel": 600},
            "PESADO":   {"kp": 87.5, "ki": 0.45,  "kd": 1.75, "vel": 350, "acel": 600}
        }
        self.perfil_atual = "LEVE"

        self._inicializar_hardware()  # Chama o método privado de inicialização de hardware

    def _inicializar_hardware(self):  # Função interna para conectar os motores e tratar erros de hardware
        try:  # Tenta inicializar os motores de tração principal
            self.motor_esq = Motor(Port.E, Direction.COUNTERCLOCKWISE)  # Motor esquerdo na porta E com rotação invertida
            self.motor_dir = Motor(Port.D)  # Motor direito na porta D com rotação normal
            self.drive = DriveBase(self.motor_esq, self.motor_dir, wheel_diameter=58.1, axle_track=110)  # Define a base com diâmetro da roda de 58.1mm e distância entre eixos de 110mm
            self.drive.use_gyro(True)  # Ativa o uso do giroscópio interno para manter o robô reto
            self.tracao_ok = True  # Marca a tração como operacional após o sucesso
        except Exception as e:  # Captura falhas de conexão nos motores principais
            print(f"[ERRO CRÍTICO] Falha nos Motores de Tração: {e}")  # Imprime mensagem de erro no terminal
            self.hub.light.on(Color.RED)  # Acende a luz vermelha no Hub indicando erro
            return  # Interrompe a inicialização do robô

        try:  # Tenta conectar o motor do acessório A
            self.garra_a = Motor(Port.A)  # Liga o motor da garra A na porta A
        except Exception:  # Trata a ausência da garra A
            print("[AVISO] Garra A (Porta A) não detetada.")  # Avisa no terminal que a garra A não foi ligada

        try:  # Tenta conectar o motor do acessório B
            self.garra_b = Motor(Port.B)  # Liga o motor da garra B na porta B
        except Exception:  # Trata a ausência da garra B
            print("[AVISO] Garra B (Porta B) não detetada.")  # Avisa no terminal que a garra B não foi ligada

        self.hub.light.on(Color.GREEN)  # Acende a luz verde no Hub indicando prontidão
        self.perfil("LEVE")  # Aplica o perfil LEVE por defeito na inicialização

    def perfil(self, nome: str):  # Função para alterar o perfil de condução PID e velocidades
        if not self.tracao_ok: return  # Ignora se a tração não estiver pronta
        nome_u = nome.upper()
        self.perfil_atual = nome_u if nome_u in self.PERFIS else "LEVE"
        cfg = self.PERFIS[self.perfil_atual]  # Procura o perfil pelo nome ou usa LEVE como padrão
        self.drive.heading_control.pid(kp=cfg["kp"], ki=cfg["ki"], kd=cfg["kd"])  # Atualiza os ganhos do controlo PID de rumo
        self.drive.settings(straight_speed=cfg["vel"], straight_acceleration=cfg["acel"])  # Atualiza as configurações de velocidade e aceleração

    def largada(self, nome_perfil: str = "LEVE"):  # Prepara o robô para iniciar uma missão
        if not self.tracao_ok: return  # Verifica se os motores de tração estão ativos
        self.drive.stop()  # Garante que a base está totalmente parada
        wait(50)  # Aguarda 50 milissegundos para estabilização
        self.hub.imu.reset_heading(0)  # Reinicia a leitura do giroscópio para 0 graus
        self.perfil(nome_perfil)  # Aplica o perfil selecionado para a largada
        self.hub.light.on(Color.GREEN)  # Luz verde no Hub confirmando início de missão
        self.cronometro.reset()  # Reinicia o temporizador automático para 0 segundos
        print(f"\n[LARGADA] Cronómetro iniciado | Perfil: {nome_perfil}")  # Exibe no terminal as informações da largada

    def tempo(self) -> float:  # Retorna e exibe o tempo decorrido da missão
        segundos = self.cronometro.time() / 1000.0  # Converte o tempo do cronómetro de ms para segundos
        print(f"[TEMPO] {segundos:.2f}s")  # Imprime o tempo atual com duas casas decimais no terminal
        return segundos  # Retorna o valor numérico do tempo em segundos

    def andar(
        self,
        distancia_cm: float,
        velocidade: float = None,
        aceleracao: float = None,
        desaceleracao: float = None,
        kp_sync: float = 1.2,
        kp_gyro: float = 12.0,
        ki_gyro: float = 0.15,
        kd_gyro: float = 2.5,
    ):
        """Move o robô em linha reta com PID forte no giroscópio, sincronismo de encoders e desaceleração."""
        if not self.tracao_ok or distancia_cm == 0:
            return

        def _calcular_desaceleracao(vel_max: float, taxa_desacel: float, restante_graus: float, vel_min: float) -> float:
            if restante_graus <= 0:
                return vel_min
            fator = max(0.2, min(2.5, taxa_desacel / 600.0))
            zona_freio = max(50.0, (vel_max / 2.5) / fator)
            if restante_graus >= zona_freio:
                return vel_max
            proporcao = restante_graus / zona_freio
            return vel_min + (vel_max - vel_min) * proporcao

        cfg = self.PERFIS.get(self.perfil_atual, self.PERFIS["LEVE"])
        v_orig, a_orig, _, _ = self.drive.settings()
        v_exec = abs(velocidade) if velocidade is not None else v_orig
        a_ref = abs(aceleracao) if aceleracao is not None else cfg.get("acel", a_orig)
        d_exec = abs(desaceleracao) if desaceleracao is not None else a_ref

        # Converte cm para graus da roda (Diâmetro de 58.1 mm -> Perímetro ≈ 182.5 mm por 360°)
        graus_alvo = (abs(distancia_cm) * 10.0 / 182.5) * 360.0
        direcao_sinal = 1 if distancia_cm > 0 else -1
        rumo_alvo = self.hub.imu.heading()

        # Zera os encoders para iniciar a contagem limpa
        self.motor_esq.reset_angle(0)
        self.motor_dir.reset_angle(0)

        integral_gyro = 0.0
        erro_anterior = rumo_alvo - self.hub.imu.heading()
        dt_s = 0.01

        while True:
            pos_esq = self.motor_esq.angle() * direcao_sinal
            pos_dir = self.motor_dir.angle() * direcao_sinal
            progresso = (pos_esq + pos_dir) / 2.0
            if progresso >= graus_alvo:
                break

            restante = max(0.0, graus_alvo - progresso)
            vel_min_local = 140.0 if direcao_sinal > 0 else 180.0
            vel_atual = _calcular_desaceleracao(v_exec, d_exec, restante, vel_min_local)

            # PID forte de rumo pelo giroscópio
            erro_rumo = rumo_alvo - self.hub.imu.heading()
            if abs(erro_rumo) < 25.0:
                integral_gyro = max(-150.0, min(150.0, integral_gyro + erro_rumo * dt_s))
            else:
                integral_gyro = 0.0
            derivada_gyro = (erro_rumo - erro_anterior) / dt_s
            erro_anterior = erro_rumo

            u_gyro = (kp_gyro * erro_rumo) + (ki_gyro * integral_gyro) + (kd_gyro * derivada_gyro)
            limite_correcao = max(250.0, vel_atual * 0.75)
            u_gyro = max(-limite_correcao, min(limite_correcao, u_gyro))

            # Sincronismo leve entre encoders no sentido do movimento
            u_sync = (pos_esq - pos_dir) * kp_sync

            if direcao_sinal > 0:
                esq_mag = vel_atual - u_sync + u_gyro
                dir_mag = vel_atual + u_sync - u_gyro
            else:
                esq_mag = vel_atual - u_sync - u_gyro
                dir_mag = vel_atual + u_sync + u_gyro

            self.motor_esq.run(esq_mag * direcao_sinal)
            self.motor_dir.run(dir_mag * direcao_sinal)

            wait(10)

        self.motor_esq.hold()
        self.motor_dir.hold()
        self.tempo()

    def girar(self, angulo_absoluto: float, velocidade: float = 220):
        """Gira o robô no próprio eixo até o ângulo giroscópico absoluto usando os motores diretamente."""
        if not self.tracao_ok:
            return
        try:
            self.drive.stop()
        except Exception:
            pass
        wait(20)

        vel_max = abs(velocidade)
        tolerancia = 0.6
        cronometro_giro = StopWatch()

        while cronometro_giro.time() < 5000:
            erro = angulo_absoluto - self.hub.imu.heading()
            if abs(erro) <= tolerancia:
                break

            direcao = 1 if erro > 0 else -1
            abs_erro = abs(erro)

            # Desacelera nos últimos 18 graus para não passar do ponto
            if abs_erro < 18.0:
                vel_atual = max(55.0, min(vel_max, abs_erro * 14.0))
            else:
                vel_atual = vel_max

            # Giro no próprio eixo: heading positivo = sentido horário (esq frente, dir trás)
            self.motor_esq.run(vel_atual * direcao)
            self.motor_dir.run(-vel_atual * direcao)
            wait(10)

        self.motor_esq.hold()
        self.motor_dir.hold()
        print(f"[GIRO] Alvo: {angulo_absoluto}° | Atual: {self.hub.imu.heading():.1f}°")
        self.tempo()

    def girar_relativo(self, angulo_relativo: float, velocidade: float = 220):
        """Gira o robô relativamente à posição atual."""
        if not self.tracao_ok:
            return
        alvo = self.hub.imu.heading() + angulo_relativo
        self.girar(alvo, velocidade)

    def alinhar_parede(self, tempo_ms: int = 1200, angulo_pos_alinhamento: float = 0, velocidade_re: float = -150):  # Alinha o robô contra uma parede
        if not self.tracao_ok: return  # Aborta se a tração não estiver operacional
        self.drive.drive(velocidade_re, 0)  # Aplica tração contínua para trás na velocidade de marcha-atrás
        wait(tempo_ms)  # Mantém a tração pressionada contra a parede durante o tempo especificado
        self.drive.stop()  # Para os motores de tração
        wait(50)  # Aguarda 50 milissegundos para o robô estabilizar na parede
        self.hub.imu.reset_heading(angulo_pos_alinhamento)  # Redefine a orientação do giroscópio para o valor indicado
        self.tempo()  # Imprime e regista o tempo decorrido após o alinhamento

    def mover_garra_a(self, graus: float, velocidade: float = 350, aceleracao: float = None, esperar: bool = True):  # Move a garra da porta A
        if not self.garra_a: return  # Aborta se o motor da garra A não estiver presente
        v_max_orig, a_max_orig = self.garra_a.control.limits()[:2]  # Salva os limites originais do motor da garra A
        if aceleracao is not None:  # Se uma aceleração foi especificada
            self.garra_a.control.limits(speed=abs(velocidade), acceleration=abs(aceleracao))  # Ajusta velocidade e aceleração
        else:  # Se apenas a velocidade foi informada
            self.garra_a.control.limits(speed=abs(velocidade))  # Ajusta apenas a velocidade do motor
        self.garra_a.run_angle(abs(velocidade), graus, then=Stop.HOLD, wait=esperar)  # Roda a garra A o número de graus especificado e segura no final
        self.garra_a.control.limits(speed=v_max_orig, acceleration=a_max_orig)  # Restaura os limites originais do motor
        if esperar: self.tempo()  # Imprime o tempo decorrido se esperou a conclusão do movimento

    def mover_garra_b(self, graus: float, velocidade: float = 350, aceleracao: float = None, esperar: bool = True):  # Move a garra da porta B
        if not self.garra_b: return  # Aborta se o motor da garra B não estiver presente
        v_max_orig, a_max_orig = self.garra_b.control.limits()[:2]  # Salva os limites originais do motor da garra B
        if aceleracao is not None:  # Se uma aceleração foi especificada
            self.garra_b.control.limits(speed=abs(velocidade), acceleration=abs(aceleracao))  # Ajusta velocidade e aceleração
        else:  # Se apenas a velocidade foi informada
            self.garra_b.control.limits(speed=abs(velocidade))  # Ajusta apenas a velocidade do motor
        self.garra_b.run_angle(abs(velocidade), graus, then=Stop.HOLD, wait=esperar)  # Roda a garra B o número de graus especificado e segura no final
        self.garra_b.control.limits(speed=v_max_orig, acceleration=a_max_orig)  # Restaura os limites originais do motor
        if esperar: self.tempo()  # Imprime o tempo decorrido se esperou a conclusão do movimento

    def gabarito_garra(self, porta: str = "A", velocidade: float = 300, limite_torque_mNm: float = 250, raio_cm: float = 4.0) -> bool:  # Calibra o ponto zero mecânico da garra
        garra = self.garra_a if porta.upper() == "A" else self.garra_b  # Seleciona o motor da garra A ou B conforme o argumento
        if not garra:  # Se a garra selecionada não estiver conectada
            print(f"[GABARITO] Garra {porta} não encontrada.")  # Avisa no terminal
            return False  # Retorna falso indicando erro na calibração
        print(f"[GABARITO] Calibrando Garra {porta} (Limite: {limite_torque_mNm} mN·m)...")  # Imprime aviso de início da calibração
        garra.run(velocidade)  # Liga o motor à velocidade definida para encontrar o batente mecânico
        cronometro_limite = StopWatch()  # Inicializa o cronómetro de segurança contra bloqueios
        while cronometro_limite.time() < 4000:  # Ciclo de verificação durante no máximo 4 segundos (timeout)
            torque_atual = abs(garra.load())  # Lê a carga de torque atual no motor em mN·m
            if torque_atual >= abs(limite_torque_mNm) or garra.stalled():  # Se atingiu o torque limite ou se o motor bloqueou
                garra.hold()  # Segura o motor na posição do batente físico
                garra.reset_angle(0)  # Redefine o encoder do motor para 0 graus no ponto mecânico
                forca_N = (torque_atual / 1000.0) / (raio_cm / 100.0) if raio_cm > 0 else 0  # Calcula a força em Newtons exercida no braço
                peso_g = (forca_N / 9.81) * 1000.0  # Estima o peso equivalente em gramas
                print(f"[GABARITO] Garra {porta} calibrada em 0°! Torque: {torque_atual} mN·m | Força: {forca_N:.2f} N | Peso Est.: {peso_g:.1f} g")  # Imprime telemetria
                self.tempo()  # Regista o tempo da operação
                return True  # Retorna verdadeiro indicando sucesso na calibração
            wait(20)  # Aguarda 20 milissegundos antes da próxima leitura de torque
        garra.stop()  # Desliga o motor caso atinja o tempo limite de segurança
        print(f"[GABARITO] Tempo limite excedido sem detetar ponto mecânico.")  # Avisa que houve timeout
        self.tempo()  # Regista o tempo da operação
        return False  # Retorna falso indicando falha na calibração

    def curva(self, raio_cm: float, angulo: float, velocidade: float = None):  # Executa uma curva em arco suave
        if not self.tracao_ok: return  # Aborta se a tração não estiver pronta
        v_orig, _, _, _ = self.drive.settings()  # Lê a velocidade original configurada na base
        v_exec = abs(velocidade) if velocidade is not None else v_orig  # Define a velocidade de curva ou usa a original
        raio_mm = raio_cm * 10.0  # Converte o raio de centímetros para milímetros
        self.drive.settings(straight_speed=v_exec)  # Ajusta a velocidade linear antes do movimento em curva
        self.drive.curve(radius=raio_mm, angle=angulo)  # Executa o arco com o raio e o ângulo especificados
        self.drive.settings(straight_speed=v_orig)  # Restaura a velocidade original da base
        self.tempo()  # Imprime e regista o tempo decorrido após a curva

    def checar_bateria(self) -> int:  # Monitoriza a tensão e nível da bateria do Hub
        tensao = self.hub.battery.voltage()  # Lê a tensão atual da bateria em milivolts (mV)
        porcentagem = max(0, min(100, int((tensao - 7200) / (8300 - 7200) * 100)))  # Calcula a percentagem da bateria com base na faixa operacional
        print(f"[TELEMETRIA] Tensão: {tensao}mV | Bateria: {porcentagem}%")  # Exibe a leitura de bateria no terminal
        if tensao < 7400:  # Se a tensão estiver abaixo do limite seguro de 7.4V
            self.hub.light.on(Color.RED)  # Liga a luz vermelha no Hub indicando alerta de bateria
            self.hub.speaker.beep(frequency=300, duration=800)  # Emite um aviso sonoro grave de bateria fraca
            print("[ALERTA] Bateria fraca!")  # Imprime aviso de alerta
        return porcentagem  # Retorna a percentagem de bateria

    def pivot(self, angulo_relativo: float, velocidade: float = 500, roda_frente: str = "ESQ"):
        """
        Gira o robô fazendo apenas uma roda girar enquanto a outra fica travada (hold),
        usando o giroscópio para precisão exata sem conflito com o DriveBase.
        """
        if not self.tracao_ok or angulo_relativo == 0:
            return

        try:
            self.drive.stop()
        except Exception:
            pass

        alvo = self.hub.imu.heading() + angulo_relativo

        if roda_frente.upper() == "ESQ":
            motor_ativo = self.motor_esq
            motor_eixo = self.motor_dir
            direcao = 1 if angulo_relativo > 0 else -1
        else:
            motor_ativo = self.motor_dir
            motor_eixo = self.motor_esq
            direcao = -1 if angulo_relativo > 0 else 1

        motor_eixo.hold()

        while True:
            erro = alvo - self.hub.imu.heading()

            if (angulo_relativo > 0 and erro <= 1) or (angulo_relativo < 0 and erro >= -1):
                break

            if abs(erro) < 15:
                vel_atual = max(100, abs(erro) * 25)
            else:
                vel_atual = abs(velocidade)

            motor_ativo.run(vel_atual * direcao)
            wait(5)

        motor_ativo.hold()
        motor_eixo.hold()
        self.tempo()


# Criação da instância global do robô e atalhos diretos para facilitar as chamadas nos módulos
bot = RoboMundial()  # Instancia a classe principal RoboMundial
largada = bot.largada  # Mapeia o comando de largada
perfil = bot.perfil  # Mapeia o comando de perfil
tempo = bot.tempo  # Mapeia a leitura de tempo
andar = bot.andar  # Mapeia o comando de andar reto
girar = bot.girar  # Mapeia o comando de girar absoluto
girar_relativo = bot.girar_relativo  # Mapeia o comando de girar relativo
alinhar_parede = bot.alinhar_parede  # Mapeia o alinhamento na parede
mover_garra_a = bot.mover_garra_a  # Mapeia a movimentação da garra A
mover_garra_b = bot.mover_garra_b  # Mapeia a movimentação da garra B
gabarito_garra = bot.gabarito_garra  # Mapeia a calibração de garra
checar_bateria = bot.checar_bateria  # Mapeia a verificação da bateria
curva = bot.curva  # Mapeia o comando de curva em arco
hub = bot.hub  # Mapeia o acesso direto ao Hub
pivot = bot.pivot