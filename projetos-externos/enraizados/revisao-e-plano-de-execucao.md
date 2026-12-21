# Enraizados — Revisão do Playbook e Plano de Execução

> **Data:** 21/12/2026 · **Complementa:** `playbook-low-ticket-raiz.md` (não o substitui).
> As regras do playbook continuam valendo. Este documento aponta o que falta para operar,
> faz as contas de margem e traz um cronograma realista a partir de hoje.
> Legenda: ✅ fato · 🎯 decisão · 🔬 hipótese · ⏳ pendência.

---

## 1. Leitura direta

O playbook está sólido na lógica de oferta (tangibilizar com o calendário de 31 dias, dor
única, checkout limpo, sem order bump antes de ROI 2) e na estrutura de tráfego em 3 fases.
Para virar operação faltam cinco coisas: **definir o que é "ROI"**, **as contas de margem com
taxa da plataforma**, **a verba da Fase 1 e o limite de R$ 500 da Fase 2**, **um critério
estatístico mínimo para chamar um criativo de vencedor** e — o ponto mais urgente — **o
calendário**: hoje é 21/12 e o produto é "de Janeiro".

---

## 2. Correções e lacunas do playbook

### 2.1 "ROI 2" significa ROAS 2 (faturamento ÷ gasto) — 🎯

Os números do playbook (ROI 2, 2,5, 3) só fazem sentido como **ROAS = faturamento bruto das
vendas ÷ gasto em anúncios**. ROI no sentido contábil (lucro ÷ investimento) igual a 2 exigiria
um CPA muito menor. Todo painel e todo gate usam **ROAS**, medido assim:

- **Fonte de verdade das vendas:** relatório da Hotmart com UTMs (`utm_campaign`,
  `utm_content` = nome do criativo), não só o número da Meta. A Meta tende a atribuir a mais ou
  a menos dependendo da janela; os dois números devem ser conferidos diariamente.

### 2.2 Contas de margem — 🔬 (confirmar taxa vigente da Hotmart e o imposto)

Premissa de taxa da plataforma: **9,9% + R$ 1,00 por venda** (⏳ confirmar no contrato atual).

| | R$ 46,90 | R$ 67,00 |
|---|---|---|
| Taxa da plataforma | R$ 5,64 | R$ 7,63 |
| Líquido por venda (antes de imposto) | R$ 41,26 | R$ 59,37 |
| CPA máximo para ROAS 2 | R$ 23,45 | R$ 33,50 |
| CPA máximo para ROAS 2,5 (gate da Fase 1) | R$ 18,76 | R$ 26,80 |
| Lucro por venda no limite de ROAS 2 | R$ 17,81 | R$ 25,87 |
| ROAS de empate (zero a zero) | ≈ 1,14 | ≈ 1,13 |

**O que isso diz sobre o preço:** a R$ 67 o CPA permitido sobe 43%. O R$ 67 só perde para o
R$ 46,90 se a taxa de conversão cair **mais de 30%** com o aumento de preço (com a mesma
conversão relativa ao gasto, ROAS₆₇ = 1,43 × ROAS₄₆,₉₀ × razão de conversão; empata em 0,70).
Recomendação 🎯: **testar R$ 67 no lançamento do novo formato (Rotina/Kit de 31 dias)**, como o
playbook sugere, e manter os R$ 46,90 para quem já é assinante (⏳ decisão da operação).

⏳ **Imposto:** o regime tributário (Simples Nacional, faixa) tira mais alguns pontos do
líquido. Incluir quando a operação informar.

### 2.3 Fase 1 sem verba definida + vencedor sem mínimo de vendas — 🔬

O playbook diz "verba de teste por conjunto" sem valor. Com ticket baixo, **uma única venda
de sorte faz um criativo parecer vencedor** (1 venda em R$ 15 de gasto = ROAS 3,1). Proposta:

- **Critério de vencedor:** ROAS ≥ 2,5 **e no mínimo 3 compras** no período de 3 dias.
- **Verba por conjunto** suficiente para que um criativo bom consiga 3 compras:
  - a R$ 46,90 → **≈ R$ 20/dia por conjunto** → R$ 200/dia → **≈ R$ 600 na Fase 1**;
  - a R$ 67 → **≈ R$ 30/dia por conjunto** → R$ 300/dia → **≈ R$ 900 na Fase 1**.
- Criativo com 1–2 compras e ROAS alto = **inconclusivo**, não vencedor. ⏳ Decidir se ele
  ganha mais 2 dias à mesma verba ou entra no próximo lote (o playbook manda desligar em 3
  dias; estender é ajuste nosso, precisa de aprovação).

### 2.4 Fase 2: o "R$ 500/dia" é por campanha ou total? — ⏳

Com 5 cópias de ABO Gramado:

| Degrau (5 dias cada) | Por campanha | Total (5 campanhas) a R$ 46,90 | Total a R$ 67 |
|---|---|---|---|
| 1 — 100% do preço | preço/dia | R$ 234,50/dia | R$ 335/dia |
| 2 — dobro | 2× preço/dia | R$ 469/dia | R$ 670/dia |
| 3 — "R$ 500/dia" | R$ 500 ou R$ 100? | **R$ 2.500/dia** ou R$ 500/dia | idem |

A leitura literal ("a campanha sobe para R$ 500/dia") é **por campanha = R$ 2.500/dia** com
as 5 cópias. Recomendação 🎯: subir para R$ 500 **só nas cópias que estiverem com ROAS ≥ 2 no
degrau 2** (as outras seguem no degrau 2 ou são desligadas inteiras — desligar a campanha
inteira não fere a regra de "não desligar anúncio dentro do conjunto").

### 2.5 Higiene de conta: excluir é irreversível — 🔬/⏳

- A ideia de que campanhas antigas ruins "contaminam" a conta é afirmação da metodologia, não
  comportamento documentado pela Meta. 🔬
- **Antes de excluir:** exportar os relatórios das campanhas (gasto, compras, CPA, criativos)
  para uma planilha. Exclusão não tem volta.
- ⚠️ **Não excluir nada que esteja gerando os R$ 30 mil/mês atuais.** ⏳ Confirmar de onde
  vêm essas vendas hoje (anúncios ativos? orgânico? base renovando?). Se vierem de anúncios,
  as campanhas que funcionam **ficam** e a Fase 1 sobe ao lado.

### 2.6 Política de anúncios da Meta — risco alto de reprovação — 🎯

- **Atributos pessoais:** a Meta reprova anúncios que **afirmam ou insinuam a religião de quem
  está vendo** ("Você, cristã, que…", "Você que não consegue orar…"). Os ganchos de ruminação
  devem ser escritos **em primeira pessoa** ("Eu começava janeiro firme e parava no dia 5")
  ou de forma geral ("Quem quer começar o ano lendo a Bíblia todo dia…").
- **Segmentação:** não existe mais interesse detalhado por religião. Usar **público aberto**
  (broad) — o que combina com a metodologia: o criativo faz a segmentação.

### 2.7 Pixel e evento de compra — ⏳

Antes da Fase 1: pixel da Meta configurado no produto da Hotmart, evento **Purchase**
disparando com valor, campanha otimizada para **Compra**, e **uma compra de teste** feita e
conferida no Gerenciador de Eventos.

---

## 3. O problema do calendário (o ponto mais urgente) — ⏳

Hoje é **segunda, 21/12/2026**. 1º/01/2027 cai numa **sexta**. Se os anúncios começarem só em
1º de janeiro, a sequência do playbook fica assim:

- Fase 1: 01–03/01 → Fase 2 degrau 1: 04–08/01 → degrau 2: 09–13/01 → R$ 500 a partir de 14/01.

Ou seja, **a escala só chega na metade do mês**, vendendo "31 dias de Janeiro" para quem vai
começar no dia 14 — e o teste de Fevereiro (Regra dos 20%) teria que começar por volta de
20/01. Duas saídas, que se somam:

1. **Pré-venda já em dezembro** (🎯 recomendado): rodar a Fase 1 entre **27 e 29/12** com a
   promessa "começa em 1º de janeiro". Janeiro vira a janela de escala, não de teste.
2. **Calendário sem data fixa** (🔬 testar): os quadrados são "Dia 1 a Dia 31", não "1 a 31 de
   janeiro". Quem compra no dia 14 começa o seu Dia 1 no dia 14 e tem todos os vídeos
   anteriores liberados. Isso preserva a venda na segunda quinzena. ⏳ Confirmar se a área de
   membros libera o conteúdo já gravado para quem entra depois.

---

## 4. Plano de execução datado

| Data | Entrega | Responsável |
|---|---|---|
| 21–22/12 (seg–ter) | Decisões: preço (R$ 67 x R$ 46,90), nome final, calendário com ou sem data, leitura do R$ 500. Auditoria da conta + exportação dos relatórios. Confirmar origem dos R$ 30 mil/mês. | Operação |
| 22–23/12 | Calendário de 31 dias (PDF imprimível + versão marcável na tela). Página de vendas com o calendário acima da dobra. | Design + copy |
| 23/12 | Produto na Hotmart com nome novo, preço, **checkout limpo (sem bump)**, pixel, compra de teste. | Tráfego |
| 23 ou 26/12 | Gravação dos 10 criativos (roteiros na seção 5). Imprimir o calendário antes. | Pastora Gabriela |
| 26/12 | Edição, legendas, revisão contra o protocolo (dedo no produto nos 3 primeiros segundos; ganchos em 1ª pessoa). | Edição |
| 27–29/12 | **Fase 1** — 1-1-1 ABO, 10 conjuntos, pré-venda. | Tráfego |
| 30/12 | **Gate da Fase 1.** ≥ 4 vencedores → Fase 2. < 4 → novo lote de 10 (gravação 30–31/12). | Tráfego + Pastora |
| 31/12–04/01 | Fase 2, degrau 1 (5 cópias de ABO Gramado). | Tráfego |
| 05–09/01 | Degrau 2 (dobro). | Tráfego |
| a partir de 10/01 | Degrau 3 nas cópias com ROAS ≥ 2. Liberar teste de order bump/recorrência **só se o ROAS ≥ 2 estiver consolidado**. | Tráfego |
| ~15/01 | Roteiros e gravação dos criativos de **Fevereiro**. | Pastora + copy |
| ~20/01 | Fase 1 de Fevereiro dentro dos 20% da verba. | Tráfego |

---

## 5. Matriz dos 10 criativos (Fase 1)

Cada linha é uma peça **diferente de verdade** (cenário + gancho + cena). Todos abrem com o dedo
no produto nos 3 primeiros segundos. Ganchos em primeira pessoa ou gerais (seção 2.6).

| # | Suporte | Gancho de ruminação (abertura) | Cena de uso |
|---|---|---|---|
| 1 | Calendário impresso na geladeira | "Todo ano eu começava janeiro firme na Palavra… e no dia 5 já tinha parado." | Marca o Dia 1 com caneta |
| 2 | Calendário na mesa do café | "Eu acordava e pegava o celular antes da Bíblia. Todo dia." | Marca o dia e abre o vídeo do dia no celular |
| 3 | Celular na mão (dedo na tela) | "Isso aqui é o que eu faço nos primeiros 15 minutos do meu dia em janeiro." | Rola a leitura do dia, toca no vídeo |
| 4 | Caderno de oração aberto + calendário colado | "Eu lia a Bíblia sem saber por onde começar e desistia." | Mostra a leitura do dia ao lado do quadrado |
| 5 | Notebook (dedo na tela) | "31 quadrados. Um por dia. Foi assim que eu parei de largar no meio." | Clica em "concluído" |
| 6 | Calendário com vários dias marcados (simulação de progresso) | "Olha a diferença entre o meu janeiro do ano passado e esse." | Passa o dedo pelos dias marcados |
| 7 | Tablet no sofá à noite | "Quem quer começar o ano orando todo dia, mas não sabe como manter…" | Mostra o vídeo inédito do dia |
| 8 | Calendário impresso saindo da impressora | "Imprime, cola na geladeira e marca um quadrado por dia." | Recorta/cola o calendário |
| 9 | Close nas mãos marcando o calendário (sem rosto) | "Eu tinha vergonha de começar e parar de novo." | Marca o dia, corta para o ao vivo opcional |
| 10 | Pastora segurando o calendário, olhando para a câmera | "Eu gravei um vídeo para cada um dos 31 dias de janeiro." | Aponta para o quadrado do dia e para o celular com o vídeo |

⚠️ Itens 6 e 9 envolvem "antes e depois" de rotina — falar de **constância de hábito**, nunca
prometer resultado espiritual garantido.

---

## 6. Painel diário (o que conferir todos os dias)

Por criativo/conjunto: gasto · compras (Hotmart, por `utm_content`) · CPA · **ROAS** ·
CTR do link · CPM · frequência. Por conta: ROAS global e % da verba em teste (teto 20% na
Fase 3). Conversão do order bump (teto mínimo 30%) quando ele existir.

---

## 7. Pendências consolidadas (⏳)

1. Preço do lançamento: R$ 67 (teste) ou R$ 46,90.
2. Nome final do produto.
3. Calendário com datas de janeiro ou "Dia 1 a Dia 31".
4. "R$ 500/dia" da Fase 2: por campanha ou total.
5. Taxa atual da Hotmart e regime tributário.
6. Origem dos R$ 30 mil/mês atuais (para não excluir campanhas que vendem).
7. Área de membros libera conteúdo anterior para quem entra no meio do mês?
8. Regra para criativo inconclusivo (1–2 compras) na Fase 1.
9. Datas reais de gravação da Pastora (23/12 ou 26/12; e 30–31/12 se precisar de novo lote).
