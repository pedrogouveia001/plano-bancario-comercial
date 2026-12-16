# plano-bancario-comercial

Tracker interativo focado em **Vendas Consultivas, Gestão Comercial/de Pessoas e Ingresso Bancário em Recife** no formato **Campus v6** (mesma engine de `plano-engenharia-ia`).

Site público (GitHub Pages): <https://pedrogouveia001.github.io/plano-bancario-comercial/>

## Foco e Orçamento

- **~66% Vendas & Gestão (100% gratuito com certificado — R$ 0):**
  - Atendimento, Vendas & Negociação: **Sebrae**, **FGV Online**, **Fundação Bradesco**, **Santander Open Academy**.
  - Venda Consultiva B2B & CRM: **HubSpot Academy** (*Inbound Sales*, *Frictionless Sales*, *Sales Management*) e **Salesforce Trailhead** (CRM real dos grandes bancos).
  - Gestão Comercial, Metas & Liderança: **Sebrae** (*Gestão de Equipe de Vendas* + *Gestão de Pessoas*), **ENAP (EV.G)** (*Liderança* + *Comunicação Assertiva*) e **Fundação Bradesco** (*Estratégia de Negócios*).
  - Gestão Financeira PJ & Produtos: **FGV Corporate Finance**, **Sebrae**, **Banco Central**, **ANBIMA Edu** e **B3 Educação**.
- **~34% Certificações Comerciais Obrigatórias:** apenas **CPA (R$ 225)** e **C-Pro R (R$ 500)** = **R$ 725 total**.
- **Pagos opcionais <= R$ 200/mês:** TopInvest Simulados (**R$ 39,90/mês**) e Saint Paul LIT (**~R$ 98–129/mês**, opcional).

## Como gerar e testar

```bash
python3 src/build_plan.py
python3 src/build_html.py
python3 -m unittest discover -s tests -v
```
