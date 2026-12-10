# 🤖 Hortobots — FLL Spike Prime (Temporada 2026)

Repositório oficial de software da equipe **Hortobots** para o robô de competição da **FIRST LEGO League (FLL)**. O projeto foi desenvolvido em Python utilizando o ecossistema **Pybricks**, estruturado de forma modular para facilitar o desenvolvimento, a calibração de missões e a operação ágil na Base.

---

## 🚀 Arquitetura de Software (Pybricks)

Diferente do ambiente de programação por blocos tradicional, o uso de Python direto no microcontrolador via Pybricks permite:
- **Controle de Atitude por Giroscópio (IMU):** Navegação com orientação absoluta na mesa com base no giroscópio interno do Hub.
- **Perfis Dinâmicos de PID:** Ajuste dos ganhos $K_p$, $K_i$ e $K_d$ conforme a carga das garras (ex: perfil `PESADO` para lidar com centro de massa deslocado).
- **Curvas em Arco Contínuo:** Execução de manobras curvas em raio definido (`curva(raio_cm, angulo)`), reduzindo pausas em relação ao método de parar e girar no próprio eixo.
- **Alinhamento Mecânico Passivo:** Re-calibração do zero do giroscópio na mesa através de alinhamento em anteparo ou parede (`alinhar_parede`).
- **Telemetria de Bateria:** Monitoramento de tensão (mV) e corrente (mA) na inicialização do Hub, prevenindo variações de desempenho por bateria baixa.

---

## 📁 O que cada arquivo faz

```text
.
├── base.py                   # Núcleo cinemático (RoboMundial), PID dinâmico, IMU e controle de garras
├── slots.py                  # Gerenciador de saídas oficial com menu interativo e cronômetro
├── saida7.py                 # Rotina com sequências de curvas em arco e desengate mecânico
├── m1.py a m7.py             # Rotinas independentes de cada missão da mesa
├── forca.py                  # Diagnóstico e telemetria de carga/torque nos motores em tempo real
├── test.py                   # Rotinas de bancada para validação de motores e sensores
├── wasd.py                   # Controle manual via Hub para calibrações rápidas na mesa
└── v01/ a v40/               # Pastas de histórico de evolução da temporada (evidências para os juízes)
```

### Detalhamento dos Módulos:

* **`base.py`:** Centraliza a cinemática do robô. Instancia o Hub, motores de tração e motores auxiliares (garra A e garra B). Exporta funções de conveniência (`andar()`, `girar()`, `girar_relativo()`, `curva()`, `mover_garra_a()`, `mover_garra_b()`, `alinhar_parede()`, `checar_bateria()`).
* **`slots.py`:** Sistema de execução para os 2:30 minutos oficiais de rodada. Apresenta menu interativo no visor 5x5 do Hub Spike Prime, avança a fila de saídas automaticamente ao final de cada missão e exibe telemetria de tempo com feedback luminoso por LED (Azul = na Base aguardando; Verde = em missão; Vermelho = exceção capturada).
* **`saida7.py`:** Estratégia de saída com sequências de curvas em arco (`curva`) e manobras de desengate mecânico.
* **`m1.py` a `m7.py`:** Implementação isolada de cada missão/saída da equipe, com trajetórias, velocidades e ângulos parametrizados.
* **`forca.py`:** Ferramenta de bancada para medir o torque exercido pelos motores nos mecanismos, auxiliando no projeto mecânico das garras.
* **`test.py` & `wasd.py`:** Utilitários para bancada e testes manuais de alinhamento de sensores, atuadores e calibração de ângulo de largada.
* **`v01/` a `v40/`:** Registros das 40 versões iterativas desenvolvidas durante a temporada, ordenadas cronologicamente para avaliação dos juízes de Robot Design.

---

## 🎮 Como Operar o Robô na Mesa

### Modo Competição (Rodadas Oficiais de 2:30 min)
1. Carregue e inicie o arquivo **`slots.py`** no Hub.
2. O Hub executa a checagem de bateria (`checar_bateria`) e exibe o caractere da saída atual no visor LED (`1`, `2`, `3`, `5`, `6`, `7`, `S`).
3. Posicione o robô na Base contra o gabarito e pressione o botão central do Hub para iniciar.
4. Ao término da missão, o robô emite um bipe de confirmação, registra o tempo no console e avança o menu automaticamente para o próximo slot, otimizando o tempo de troca de acessórios pelos operadores de base.

### Modo de Treino e Ajuste Fino (Missão Individual)
Cada arquivo de missão possui o gatilho padrão do Python:
```python
if __name__ == "__main__":
    run()
```
Isso permite que os programadores testem e refinem uma única missão diretamente na bancada ou na mesa, executando o arquivo da missão (ex: `m7.py`) sem necessidade de abrir o menu geral.

---

## 🏅 Evidências do Processo de Engenharia (Para os Juízes da FLL)

Para demonstrar o ciclo de engenharia (Planejar ➔ Construir ➔ Testar ➔ Melhorar), o repositório mantém:
1. **Código Atual Ativo (Raiz):** Pronto para execução direta no robô.
2. **Pastas Datadas (`v01/` a `v40/`):** Evidência física de cada iteração, ordenadas em ordem cronológica crescente de setembro a dezembro.
3. **Histórico do Git e Tags:** Linha do tempo auditável de cada ajuste com tags nos marcos principais (`v12-outubro`, `v22-oficial-novembro`).

---

## 🧭 Padrão de Versionamento da Equipe (Diretrizes Git)

Para manter a integridade do código e evitar perdas de versões estáveis durante a temporada, a equipe Hortobots adota as seguintes práticas:

### 1. Commits Pequenos e Frequentes
Em vez de commits gigantes que misturam alterações de várias missões, cada ajuste testado na mesa deve gerar um commit focado com mensagem descritiva:
```bash
git add m7.py
git commit -m "fix(m7): ajusta angulo de saida para 24 graus e reduz velocidade de aproximacao"
```

### 2. Uso de Branches para Experimentações
Quando for testar uma mecânica nova, outro perfil de PID ou uma trajetória de risco, utilize uma branch dedicada para não interferir na versão homologada:
```bash
git switch -c teste-arco-saida7   # Cria e entra na branch de teste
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
- **v24 (10/Nov/2026) & v25 (11/Nov/2026):** Transição arquitetural para a nomenclatura oficial por saídas (`S1.py` a `S6.py`), inclusão da rotina de segurança `soltar_motores()` (desativação do PID de posição e coast completo dos motores ao final de cada slot ou interrupção) e adição do Slot "0" no menu do Hub.
- **v26 (13/Nov/2026 - 13h), v27 (13/Nov/2026 - 14h) & v28 (13/Nov/2026 - 15h):** Testes de aceleração na `S2` (impulso direto a 800 mm/s) e `S3` (avanço de 70 cm), integração de `checar_bateria()` nas rotinas e exploração do módulo auxiliar `S1S.py`.
- **v29 (16/Nov/2026):** Otimização da curvatura de aproximação na `S5` com arco de precisão (raio -510.55 cm a 6.42°) e estabilização de tração.
- **v30 (17/Nov/2026 - 10h) & v31 (17/Nov/2026 - 11h):** Refinamento da saída `S5.py` (ajuste angular para 32° relativo, curva de saída com raio de 180 cm a -45° e 4 ciclos de acoplamento linear repetido com recuo de garra A a -3600°).
- **v32 (17/Nov/2026 - 12h):** Adição da saída `S7.py` e ajustes nas rotinas `S3.py`, `S4.py` e `S6.py`.
- **v33 (23/Nov/2026) & v34 (24/Nov/2026):** Refinamentos contínuos nas rotinas de saída `S1.py` a `S7.py`.
- **v35 (26/Nov/2026):** Adição do módulo auxiliar `ST.py` e atualizações em `base.py`, `S1.py`, `S4.py`, `S5.py` e `S7.py`.
- **v36 (27/Nov/2026 - 07h) & v37 (27/Nov/2026 - 09h):** Ajustes finos finais em `S1.py`, `S5.py` e `slots.py`.
- **v38 (27/Nov/2026 - 10h):** Atualizações na estrutura da `S7.py` e ajustes no núcleo `base.py`.
- **v39 (09/Dez/2026 - 07h) & v40 (09/Dez/2026 - 10h):** Refinamentos em `S1.py`, `S5.py` e `base.py`.
