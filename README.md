# 🤖 Hortobots — FLL Spike Prime (Temporada 2026)

Repositório oficial de software da equipe **Hortobots** para o robô de competição da **FIRST LEGO League (FLL)**. O projeto foi desenvolvido em Python utilizando o ecossistema **Pybricks**, estruturado de forma modular para facilitar o desenvolvimento, a calibração de missões e a operação ágil na Base.

---

## 🚀 Arquitetura de Software (Pybricks)

Diferente do ambiente de programação por blocos tradicional, o uso de Python direto no microcontrolador via Pybricks permite:
- **Controle Reto em Malha Fechada (`andar()`):** Combina controle PID no giroscópio (`kp_gyro`, `ki_gyro`, `kd_gyro`), sincronismo entre encoders (`kp_sync`) e rampa de desaceleração progressiva para paradas consistentes.
- **Giro Direto por IMU e Pivô (`girar()`, `girar_relativo()`, `pivot()`):** Controle angular direto nos motores com desaceleração nos últimos 18° e tolerância de 0.6° no giro no próprio eixo, além de giro em pivô travando uma roda (`hold()`) enquanto a outra gira guiada pelo IMU.
- **Perfis Dinâmicos de Condução:** Ajuste dos ganhos $K_p$, $K_i$ e $K_d$ e limites de velocidade/aceleração conforme a carga e o objetivo da saída (`LEVE`, `VELOZ`, `RETORNO`, `PRECISAO`, `PESADO`).
- **Curvas em Arco Contínuo:** Execução de manobras curvas com raio e ângulo definidos (`curva(raio_cm, angulo)`).
- **Alinhamento Mecânico e Calibração de Garra:** Re-calibração do zero do giroscópio em parede (`alinhar_parede()`) e detecção automática de batente mecânico por limite de torque (`gabarito_garra()`).
- **Telemetria de Bateria:** Monitoramento de tensão (mV) e estimativa de carga (`checar_bateria()`) com alerta luminoso e sonoro abaixo de 7.4V.
- **Liberação Segura de Motores (`soltar_motores()`):** Corte ativo do PID (`dc(0)` e `Stop.COAST`) nos motores de tração e garras ao término de cada saída, ao interromper com o botão central ou ao sair pelo slot `"0"`.

---

## 📁 O que cada arquivo faz

```text
.
├── base.py                   # Núcleo cinemático (RoboMundial), perfis PID, IMU, pivô e controle de garras
├── slots.py                  # Gerenciador oficial de saídas (menu 1, 2, B, 3, 4, 5, P, 6, 0) e cronômetro
├── S1.py a S6.py             # Rotinas das 6 saídas principais de competição
├── ST.py & SP.py             # Saídas mapeadas nos slots "B" (ST) e "P" (SP) do menu do Hub
├── S7.py                     # Rotina auxiliar / base de apoio fora do menu principal
├── forca.py                  # Diagnóstico e telemetria de carga/torque nos motores em tempo real
├── test.py                   # Rotinas de bancada para validação de motores e encoders
├── wasd.py                   # Controle manual teleoperado via terminal para calibrações rápidas
├── Design_Roteiro.md         # Roteiro estruturado de Design do Robô para apresentação aos juízes
└── v01/ a v42/               # Pastas de histórico de evolução da temporada (evidências para os juízes)
```

### Detalhamento dos Módulos

* **`base.py`:** Centraliza a cinemática e o controle do robô (`RoboMundial`, rodas de 58.1 mm e eixo de 110 mm, tração nas portas `E` e `D`, garras nas portas `A` e `B`). Exporta atalhos globais (`largada()`, `perfil()`, `tempo()`, `andar()`, `girar()`, `girar_relativo()`, `pivot()`, `curva()`, `alinhar_parede()`, `mover_garra_a()`, `mover_garra_b()`, `gabarito_garra()`, `checar_bateria()`).
* **`slots.py`:** Sistema de execução para os 2:30 minutos oficiais de rodada. Exibe menu interativo no visor 5x5 do Hub (`SEQUENCIA = ["1", "2", "B", "3", "4", "5", "P", "6", "0"]`), avança automaticamente para o próximo slot após conclusão, captura interrupções no botão central mantendo o cursor no slot atual para reteste imediato e aplica `soltar_motores()` entre saídas. Feedback por LED: **Azul** = aguardando na Base; **Verde** = saída em execução; **Amarelo** = encerramento seguro pelo slot `0`; **Vermelho** = exceção capturada.
* **`S1.py` a `S6.py`:** Implementação isolada das 6 saídas principais de competição da equipe, com trajetórias, velocidades, acelerações e atuação de garras parametrizadas.
* **`ST.py` e `SP.py`:** Saídas adicionais integradas ao menu oficial do Hub (`"B": ST.run` entre as saídas 2 e 3, e `"P": SP.run` entre as saídas 5 e 6).
* **`S7.py`:** Módulo auxiliar mantido fora do menu principal de slots para testes e estratégias extras.
* **`forca.py`:** Ferramenta de bancada para medir torque (`mN·m`), força (`N`) e peso estimado (`g`) nos motores das garras.
* **`test.py` & `wasd.py`:** Utilitários para validação individual de portas/motores e teleoperação via teclado no terminal.
* **`Design_Roteiro.md`:** Documentação de apoio para a sala de Design do Robô (estratégia, programação, mecânica, iterações e roteiro de viagens).
* **`v01/` a `v42/`:** Registros das 42 versões iterativas desenvolvidas durante a temporada (04/Set a 12/Dez/2026), ordenadas cronologicamente para avaliação dos juízes de Robot Design.

---

## 🎮 Como Operar o Robô na Mesa

### Modo Competição (Rodadas Oficiais de 2:30 min)
1. Carregue e inicie o arquivo **`slots.py`** no Hub.
2. O visor 5x5 do Hub exibe o caractere da saída atual (`1`, `2`, `B`, `3`, `4`, `5`, `P`, `6`, `0`) com o LED em **Azul**.
3. Posicione o robô na Base contra o gabarito e pressione o botão central do Hub para iniciar a saída.
4. Ao término da saída, o robô solta os motores (`soltar_motores()`), emite um bipe de confirmação, registra o tempo no console e avança o menu automaticamente para o próximo slot.
5. Caso precise abortar uma saída no meio, pressione o botão central: os motores são liberados imediatamente e o menu retorna para o mesmo slot. Para encerrar o `slots.py` com segurança, selecione o slot **`0`**.

### Modo de Treino e Ajuste Fino (Saída Individual)
Cada arquivo de saída (`S1.py` a `S7.py`, `ST.py`, `SP.py`) possui o gatilho padrão do Python:
```python
if __name__ == "__main__":
    run()
```
Isso permite que os programadores testem e refinem uma única saída diretamente na bancada ou na mesa sem precisar abrir o menu geral.

---

## 🏅 Evidências do Processo de Engenharia (Para os Juízes da FLL)

Para demonstrar o ciclo de engenharia (Planejar ➔ Construir ➔ Testar ➔ Melhorar), o repositório mantém:
1. **Código Atual Ativo (Raiz):** Versão final de competição (`v42`) pronta para execução direta no robô.
2. **Pastas Datadas (`v01/` a `v42/`):** Evidência física de cada iteração, ordenadas em ordem cronológica crescente de setembro a dezembro de 2026.
3. **Histórico do Git e Tags:** Linha do tempo auditável de cada ajuste com tags nos marcos principais (`v12-outubro`, `v22-oficial-novembro`).

---

## 🧭 Padrão de Versionamento da Equipe (Diretrizes Git)

Para manter a integridade do código e evitar perdas de versões estáveis durante a temporada, a equipe Hortobots adota as seguintes práticas:

### 1. Commits Pequenos e Frequentes
Em vez de commits gigantes que misturam alterações de várias saídas, cada ajuste testado na mesa deve gerar um commit focado com mensagem descritiva:
```bash
git add S5.py
git commit -m "fix(S5): ajusta angulo de aproximacao e tempo de estabilizacao"
```

### 2. Uso de Branches para Experimentações
Quando for testar uma mecânica nova, outro perfil de PID ou uma trajetória de risco, utilize uma branch dedicada para não interferir na versão homologada:
```bash
git switch -c teste-pivot-s4   # Cria e entra na branch de teste
# Realiza os testes na mesa...
# Se aprovado, une à main; se não, descarta sem afetar o robô principal.
```

### 3. Tags para Congelar Versões de Competição
Antes de cada etapa classificatória, regional ou torneio oficial, crie uma tag fixa para congelar o código exato que competiu:
```bash
git tag regional-2026
git push --tags
```

---

## 📜 Histórico Consolidado da Temporada (Ordem Cronológica Crescente)

- **v01 a v06 (04/Set a 21/Set/2026):** Versões iniciais de desenvolvimento, arquitetura modular base em Python/Pybricks e calibração preliminar do IMU (giroscópio).
- **v07 a v09 (01/Out a 06/Out/2026):** Adição de controle manual teleoperado (`wasd.py`), scripts de teste de bancada e expansão das rotinas `m1` a `m5`.
- **v10 a v12 (15/Out a 21/Out/2026) - Tag `v12-outubro`:** Implementação do medidor de torque nos motores (`forca.py`), transição para 6 missões e primeiro gerenciador por menu de slots.
- **v14 a v18 (27/Out a 03/Nov/2026):** Evolução contínua das rotinas de missão `m4` e `m6`, sincronismo de garras e perfis de potência dinâmicos.
- **v19 (04/Nov/2026 - Manhã):** Criação da estratégia `saida7.py` com sequências de curvas contínuas em arco.
- **v20 (04/Nov/2026 - Tarde):** Refinamento de precisão nas missões `m1`, `m3`, `m6` e `saida7`.
- **v21 (05/Nov/2026):** Adição da missão `m7.py` e consolidação de 7 rotinas independentes.
- **v22 (06/Nov/2026) - Tag `v22-oficial-novembro`:** Versão estável com 7 saídas, telemetria de bateria (`checar_bateria`), slots otimizado e rotinas completas de missões.
- **v23 (09/Nov/2026):** Consolidação da arquitetura de 7 missões com telemetria avançada de tensão/corrente e alinhamento passivo.
- **v24 (10/Nov/2026) & v25 (11/Nov/2026):** Transição arquitetural para a nomenclatura oficial por saídas (`S1.py` a `S6.py`), inclusão da rotina de segurança `soltar_motores()` (desativação do PID de posição e coast completo dos motores ao final de cada slot ou interrupção) e adição do Slot `"0"` no menu do Hub.
- **v26 (13/Nov/2026 - 13h), v27 (13/Nov/2026 - 14h) & v28 (13/Nov/2026 - 15h):** Testes de aceleração na `S2` (impulso direto a 800 mm/s) e `S3` (avanço de 70 cm), integração de `checar_bateria()` nas rotinas e exploração do módulo auxiliar `S1S.py`.
- **v29 (16/Nov/2026):** Otimização da curvatura de aproximação na `S5` com arco de precisão (raio -510.55 cm a 6.42°) e estabilização de tração.
- **v30 (17/Nov/2026 - 10h) & v31 (17/Nov/2026 - 11h):** Refinamento da saída `S5.py` (ajuste angular para 32° relativo, curva de saída com raio de 180 cm a -45° e 4 ciclos de acoplamento linear repetido com recuo de garra A a -3600°).
- **v32 (17/Nov/2026 - 12h):** Adição da saída `S7.py` e ajustes nas rotinas `S3.py`, `S4.py` e `S6.py`.
- **v33 (23/Nov/2026) & v34 (24/Nov/2026):** Refinamentos contínuos nas rotinas de saída `S1.py` a `S7.py`.
- **v35 (26/Nov/2026):** Adição do módulo auxiliar `ST.py` e atualizações em `base.py`, `S1.py`, `S4.py`, `S5.py` e `S7.py`.
- **v36 (27/Nov/2026 - 07h) & v37 (27/Nov/2026 - 09h):** Ajustes finos finais em `S1.py`, `S5.py` e `slots.py`.
- **v38 (27/Nov/2026 - 10h):** Atualizações na estrutura da `S7.py` e ajustes no núcleo `base.py` (adição do método `pivot()`).
- **v39 (09/Dez/2026 - 07h) & v40 (09/Dez/2026 - 10h):** Refinamentos em `S1.py`, `S5.py` e `base.py` (`andar()` com sincronismo por encoders).
- **v41 (12/Dez/2026 - 18h26):** Refatoração de controle em `base.py` (novos ganhos PID nos perfis `LEVE`/`VELOZ`/`RETORNO`/`PRECISAO`/`PESADO`, `andar()` com PID de giroscópio + sincronismo de encoders + rampa de desaceleração, e `girar()`/`girar_relativo()` direto nos motores com desaceleração nos últimos 18°); ajustes pré-competição em `S3.py` (perfil `VELOZ`), `S4.py` (perfil `RETORNO`, garra B a 367 deg/s e avanço de 46 cm) e `S5.py` (perfil `RETORNO`, ângulo inicial -40.5°, ajuste pós-garra e avanço de retorno).
- **v42 (12/Dez/2026 - 18h35):** Consolidação do pacote oficial de competição com a criação de `SP.py`, integração de `ST.py` (`"B"`) e `SP.py` (`"P"`) no menu do Hub em `slots.py` (`SEQUENCIA = ["1", "2", "B", "3", "4", "5", "P", "6", "0"]`) e sincronização da raiz do repositório.
