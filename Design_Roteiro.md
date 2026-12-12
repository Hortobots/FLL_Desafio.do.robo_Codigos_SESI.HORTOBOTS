# Design do Robô – Roteiro

## Introdução

*Missão fácil*: para iniciar a competição, escolhemos missões que exigem **áreas de toque amplas** e **menor precisão**.  Isso nos permite **garantir pontos rapidamente**, construir confiança no robô e criar uma base para missões mais complexas.

---

## Identificação

- **Matriz de Benefício** – documento interno que mapeia cada missão da mesa, seu valor em pontos e o nível de dificuldade.
- **Estratégia “esquerda‑primeira”** – começamos pelo lado esquerdo da mesa, onde se encontram missões como **M1, M2 e M12**. Essas missões têm áreas de toque maiores, exigindo menos precisão, facilitando os primeiros rounds.
- **Objetivo** – maximizar a pontuação nos primeiros testes, gerar dados de performance e calibrar o controlador PID antes de avançar para missões mais delicadas.

---

## Programação

- **PID (Proporcional‑Integral‑Derivativo)** – adotado como estratégia de controle principal. O PID funciona como um *corretor automático*: ele compara o caminho ideal com o movimento real do robô e corrige continuamente os desvios, garantindo **movimentos retos** e **curvas precisas**.
- **Implementação** – o perfil PID está definido em `base.py`, onde são ajustados os ganhos `Kp`, `Ki` e `Kd` para velocidade e ângulo.
- **Desafio maior** – calibrar o PID para que o robô não oscile nem seja lento. Foi necessário iterar múltiplas vezes, ajustando os parâmetros até encontrar o ponto de equilíbrio ideal.
- **Ausência de sensores** – optamos por não usar sensores externos porque o PID sozinho já entregava a precisão necessária para as missões propostas.

---

## Design (Mecânico)

- **Formato** – robô pequeno e **simétrico**, facilitando a estabilidade em qualquer direção.
- **Garra** – design de encaixe fácil e eficiente; o torno ao redor da garra auxilia no alinhamento durante a captura de objetos.
- **Estrutura** – partes robustas, porém leves, permitindo movimentos rápidos sem comprometer a repetibilidade.

---

## Criação

- **Inspirações** – vídeos do canal **Eduardo Brízida**, sessões de *Warm‑Up* e mentoria da equipe.
- **Gabaritos** – desenvolvidos a partir da observação do tapete de missões, ajustados para a parte preta da mesa.
- **Processo** – a cada rodada de teste, registramos a pontuação em planilhas, analisamos os erros e iteramos o código e a mecânica.

---

## Iteração & Evidências

- **Registro de rounds** – planilhas de pontuação e logs de execução armazenados no repositório.
- **Versionamento** – usamos GitHub para registrar cada melhoria. As pastas `v01` a `v42` foram mantidas como **evidência histórica** para os juízes, atendendo à exigência de rastreabilidade.
- **Commit pequeno e frequente** – adotamos commits curtos que descrevem claramente a mudança (ex.: *"docs(design): add full Design do Robô – Roteiro"*), mantendo a raiz sincronizada com a versão oficial das saídas (`S1.py` a `S6.py`, além de `ST.py` e `SP.py` no menu do Hub).

---

## Comunicação

- **Fluxo interno** – reuniões diárias para dividir responsabilidades (programação, mecânica, testes). Cada membro contribui com relatos de experiência que foram consolidados nas seções acima.
- **Compartilhamento** – o repositório GitHub centraliza todo o código, documentação e evidências, garantindo transparência para os juízes.

---

## Roteiro de Missões (Design Story)

| Viagem | Missões (ordem) | Pontos | Garra (Espada) | Responsável |
|--------|-----------------|--------|----------------|-------------|
| **1 – América do Norte & Europa** | M1 – Escavação superficial, M2 – Revelação do mapa, M13 – Reconstrução da estátua | **75** | Espada 1 | Giovana |
| **2 – Antártica** | M12 – Operação de resgate | **40** | Espada 2 | Vitor |
| **3 – Groenlândia** | M3 – Exploradora de Minas, M4 – Extração Segura | **70** | Espada 3 | Alice |
| **4 – África do Sul → Oriente Médio** | M11 – Pesca de Artefatos, M10 – Desequilíbrio da Balança | **60** | Espada 4 | Olavo |
| **5 – Rússia & Austrália** | M5 – Quem viveu aqui, M6 – Forja, M7 – Levantamento Pesado | **90** | Espada 4 (cópia da Espada 1) | Leandro |
| **6 – Atlântico → China → África** | M14 – Fórum, M9 – O que está à venda? | **45** | Espada 5 | Mari |

> **Narrativa**: Cada “viagem” representa uma sequência de missões que a equipe abordou como se fosse uma expedição.  O uso de diferentes “espadas” (garra‑especial) reflete a adaptação do hardware a desafios específicos – desde superfícies maiores na Antártica até curvas complexas nas missões de alto ponto.

---

## Conclusão

O nosso robô evoluiu de **um protótipo simples** a uma **máquina confiável**, capaz de executar missões de alta pontuação com **repetibilidade** e **precisão** graças ao controle PID refinado e à estratégia de desenvolvimento baseada em evidência.  Estamos prontos para a competição e confiantes de que nossa abordagem, bem documentada e rastreável, atenderá às expectativas dos juízes.

