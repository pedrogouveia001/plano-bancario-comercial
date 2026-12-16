# plano-bancario-comercial

Tracker interativo de estudos **enxuto e de baixo custo** para a **Área Comercial Bancária (Recife / Brasil)** no formato **Campus v6** (mesma engine de `plano-engenharia-ia`).

Site público (GitHub Pages): <https://pedrogouveia001.github.io/plano-bancario-comercial/>

## Regra de orçamento

- **Prioridade 100% gratuitos com certificado:** ANBIMA Edu, B3 Educação, Sebrae, Fundação Bradesco (`ev.org.br`), FGV Online, Santander Open Academy, HubSpot Academy, Banco Central e Aswath Damodaran (NYU Stern).
- **Pagos opcionais com teto de R$ 200/mês:** TopInvest Simulados (R$ 39,90/mês, cancelável) e Saint Paul LIT (~R$ 98–129/mês, totalmente opcional).
- **Mínimo obrigatório para entrar no banco:** taxa oficial **CPA (R$ 225)** + **C-Pro R (R$ 500)** = **R$ 725**. **C-Pro I (R$ 500)** e **CFP®** entram pós-ingresso (buscando reembolso do banco).

## Como gerar e testar

```bash
python3 src/build_plan.py
python3 src/build_html.py
python3 -m unittest discover -s tests -v
```
