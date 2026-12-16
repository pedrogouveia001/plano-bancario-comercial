# plano-bancario-comercial

Tracker interativo focado em **Vendas Consultivas, Gestão Comercial, Simulações Oficiais de Bancos e Ingresso em Recife** (BR + Inglês) no formato **Campus v6**.

Site público (GitHub Pages): <https://pedrogouveia001.github.io/plano-bancario-comercial/>

## O que entrega (Orçamento R$ 0 até <= R$ 200/mês)

- **Simulações Oficiais de Grandes Bancos (100% Gratuito · The Forage):** **Bank of America** (*The Private Bank*), **PNC Bank** (*Relationship Manager PJ*), **Citi** (*Personal/Institutional Banking*) e **J.P. Morgan** (*Excel/Banking*).
- **Internacionais de Elite (Coursera — Financial Aid R$ 0 ou Coursera Plus ~R$ 179/mês):** **University of Michigan** (*Successful Negotiation*), **Yale** (*Negotiation* & *Financial Markets*), **Wharton** (*Corporate Finance* & *Financial Modeling*) e **Salesforce** (*Sales Operations* / *SDR*).
- **Vendas, Gestão & CRM Gratuitos (R$ 0):** **HubSpot Academy** (*Inbound Sales*, *Frictionless Sales*, *Sales Management*), **Salesforce Trailhead**, **Sebrae**, **FGV Online**, **Fundação Bradesco**, **ENAP**, **ANBIMA Edu**, **B3 Educação**, **Santander Open Academy** e **Banco Central**.
- **Certificações Comerciais Obrigatórias:** **CPA (R$ 225)** + **C-Pro R (R$ 500)** = **R$ 725 total** (simulados opcionais TopInvest R$ 39,90/mês).
- **Portfólio Prático em Excel (R$ 0):** *Simulador Líquido Pós-IR* + *Dashboard de Carteira ABC & Funil Comercial*.

## Como gerar e testar

```bash
python3 src/build_plan.py
python3 src/build_html.py
python3 -m unittest discover -s tests -v
```
