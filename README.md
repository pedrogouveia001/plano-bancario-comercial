# plano-bancario-comercial

Tracker interativo de estudos para a **Área Comercial Bancária (Recife / Brasil)** no formato **Campus v6** (mesma engine de `plano-engenharia-ia`).

Site público (GitHub Pages): <https://pedrogouveia001.github.io/plano-bancario-comercial/>

## O que cobre

- **Degrau 1 — Entrada Comercial:** Certificação **CPA ANBIMA 2026**, cursos gratuitos de atendimento/vendas/negociação (**Sebrae**, **Fundação Bradesco**, **FGV Online**, **Santander Open Academy**) e cursos pagos de chancela bancária (**FEBRABAN Educação** e **ABBC**).
- **Degrau 2 — Alta Renda & Ingresso:** Certificação **C-Pro R**, prateleira PF/PJ + venda consultiva (**SPIN Selling** + *roleplay*) e funil de ingresso em Recife (**Sicredi, Sicoob, Unicred, Itaú, Bradesco, Santander**).
- **Degrau 3 — Especialista & CFP®:** Certificação **C-Pro I**, negociação executiva Tier 1 (**Insper** e **Saint Paul / LIT**) e **CFP® (Planejar — 8 módulos)**.
- **Degrau 4 — Private & Elite Global:** Valuation & Corporate Finance (**Aswath Damodaran / NYU Stern**) e preparação **CFA® Level I**.

## Funcionalidades do tracker

- Menu lateral agrupado por degrau com anéis circulares de progresso SVG e barra de XP segmentada.
- Acordeão por curso dentro de cada módulo, com checkboxes, horas e **links diretos verificados** para cada plataforma/certificação.
- Carga semanal flexível (padrão 8h/sem) com reempacotamento automático, **Recalcular a partir de hoje**, **Ocultar concluídas**, tema claro/escuro e backup/restauração JSON (`localStorage`).

## Como gerar e testar

```bash
python3 src/build_plan.py
python3 src/build_html.py
python3 -m unittest discover -s tests -v
```
