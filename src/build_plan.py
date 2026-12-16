# -*- coding: utf-8 -*-
"""Gera data/comercial_weeks.json e data/comercial_route.json de forma determinística.

Plano de estudos enxuto e de baixo custo para a Área Comercial Bancária (Recife / Brasil):
- Prioridade absoluta para cursos 100% gratuitos com certificado de peso (ANBIMA Edu, B3 Educação,
  Sebrae, Fundação Bradesco, FGV Online, Santander Open Academy, Banco Central, HubSpot Academy, Damodaran)
- Qualquer curso pago opcional respeita teto rígido de até R$ 200/mês (ex.: TopInvest Simulados R$ 39,90/mês,
  Saint Paul LIT ~R$ 98–129/mês)
- Certificações ANBIMA 2026 (CPA R$ 225 -> C-Pro R R$ 500 -> C-Pro I R$ 500) + CFP® somente com reembolso do banco
"""
from __future__ import annotations

import json
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"

LEVELS = {
    "base": {
        "nome": "Entrada (CPA + Grátis)",
        "pilares": [1, 2, 3],
        "meta": "Aprovar na CPA (R$ 225) + concluir cursos gratuitos de vendas, atendimento e produtos (R$ 0)",
    },
    "pleno": {
        "nome": "C-Pro R & Ingresso",
        "pilares": [4, 5, 6],
        "meta": "Aprovar na C-Pro R (R$ 500), dominar roleplay SPIN (LIT opcional <= R$ 129/mês) e entrar em Recife",
    },
    "senior": {
        "nome": "Especialista (C-Pro I)",
        "pilares": [7, 8],
        "meta": "Aprovar na C-Pro I (R$ 500 ou reembolso) + Valuation gratuito (Damodaran) para clientes PJ",
    },
    "staff": {
        "nome": "Private (c/ Bolsa Banco)",
        "pilares": [9],
        "meta": "CFP® (8 módulos) somente após ingresso e usando reembolso/subsídio do banco (R$ 0 do bolso antes)",
    },
}

INTROS = {
    1: {
        "nome": "Certificação CPA (ANBIMA 2026 · Taxa R$ 225)",
        "oque": "Certificação obrigatória de entrada do modelo ANBIMA 2026 (50 questões: 40 contextualizadas + 10 árvores de decisão, 2h30, corte 70%). Estudo gratuito no ANBIMA Edu + simulados opcionais (TopInvest R$ 39,90/mês).",
        "porque": "É a única barreira paga obrigatória para destravar triagem em bancos privados e cooperativas em Recife. Como você já fez 45/50 (90%) no Simulado #1, basta corrigir os 5 erros e fazer a prova sem gastar com cursinho caro.",
        "sai": [
            "5 erros do Simulado #1 corrigidos (FIIs, PGBL/VGBL, finanças comportamentais, ética)",
            "3 simulados balanceados >= 85% em tempo de prova",
            "Certificado CPA ANBIMA ativo gastando só a taxa oficial (R$ 225)",
        ],
    },
    2: {
        "nome": "Atendimento, Vendas & Negociação (100% Gratuito · R$ 0)",
        "oque": "Trilha 100% gratuita com certificados de instituições respeitadas por bancos e PMEs: Sebrae, Fundação Bradesco (Escola Virtual), FGV Online e Santander Open Academy.",
        "porque": "Resolve o gargalo comercial no currículo gastando R$ 0. Sebrae dialoga direto com conta PJ e cooperativas (Sicredi, Sicoob, Unicred); Fundação Bradesco e FGV dão peso imediato no RH bancário.",
        "sai": [
            "Domínio de escuta ativa, jornada do cliente e gestão de reclamações",
            "Técnicas de comunicação comercial e negociação ganha-ganha",
            "4 certificados gratuitos de peso adicionados ao currículo e LinkedIn",
        ],
    },
    3: {
        "nome": "Produtos Bancários, Mercado & Venda Consultiva (100% Gratuito · R$ 0)",
        "oque": "Trilha gratuita com certificado das próprias entidades do mercado financeiro (ANBIMA Edu, B3 Educação e Banco Central) + metodologia de venda consultiva B2B (HubSpot Academy).",
        "porque": "Substitui cursos pagos caros de prateleira bancária sem perder credibilidade: certificados oficiais da ANBIMA e da B3 (Bolsa do Brasil) falam direto com qualquer gerente de agência em Recife.",
        "sai": [
            "Microcertificações gratuitas da ANBIMA Edu (Planejamento de Investimentos, Fundos, RF/RV)",
            "Certificados gratuitos da B3 Educação (Carreira e Produtos do Mercado Financeiro)",
            "Base de venda consultiva estruturada (HubSpot Inbound Sales + Cidadania Financeira BCB)",
        ],
    },
    4: {
        "nome": "Certificação C-Pro R (ANBIMA · Taxa R$ 500)",
        "oque": "Certificação comercial de relacionamento da nova trilha ANBIMA (45 questões: 30 contextualizadas + 15 cases/árvores de decisão, 2h30). Estudo pelo ANBIMA Edu (R$ 0) + opção barata de simulados (TopInvest R$ 39,90/mês ou curso ~R$ 48–66/mês em 12x).",
        "porque": "É o selo que abre as vagas comerciais que pagam melhor (Assistente de Negócios, Gerente PJ/Alta Renda Uniclass/Select/Prime e Cooperativas). Vale cada centavo dos R$ 500 da prova.",
        "sai": [
            "4 módulos oficiais dominados (prospecção, análise do cliente/API, indicação e monitoramento)",
            "Segurança total nas 15 questões de cases e árvores de decisão",
            "Certificado C-Pro R ativo no currículo",
        ],
    },
    5: {
        "nome": "Venda Consultiva na Prática (SPIN + Roleplay + LIT Opcional <= R$ 129/mês)",
        "oque": "Prática falada de venda consultiva em 4 fases (SPIN Selling), contorno das 5 objeções clássicas de agência e opção paga enxuta dentro do teto (Saint Paul LIT ~R$ 98–129/mês — 100% opcional).",
        "porque": "Entrevista comercial em banco reprova quem só sabe teoria e trava na hora do 'me venda este produto'. O treino gravado custa R$ 0; se quiser reforço pago de escola de negócios, o LIT da Saint Paul cabe abaixo de R$ 200/mês.",
        "sai": [
            "Execução natural de Discovery -> Diagnóstico -> 3 Caixas -> Fechamento",
            "Respostas afiadas para objeções de CDB de banco digital, seguros, consórcio e queda de mercado",
            "4 simulações de roleplay gravadas e revisadas",
        ],
    },
    6: {
        "nome": "Funil Comercial Recife (CV, Cooperativas & Bancos · R$ 0)",
        "oque": "Reposicionamento de CV e LinkedIn sob NDA, 6 histórias STAR e cadência semanal de candidaturas + abordagem direta a gerentes de agência em Recife (Sicredi, Sicoob, Unicred, Itaú, Bradesco, Santander).",
        "porque": "Seu LinkedIn de Backend Dev afasta recrutadores comerciais. Em Recife, combinar CPA/C-Pro R + certificados gratuitos (Sebrae/Bradesco/ANBIMA/B3) + abordagem direta a gerentes locais fura a fila da Gupy.",
        "sai": [
            "CV comercial bancário de 1 página sem jargão de dev e 100% dentro do NDA",
            "Funil semanal rodando em cooperativas e bancos privados de Recife",
            "Ingresso CLT no setor bancário comercial",
        ],
    },
    7: {
        "nome": "Certificação C-Pro I (ANBIMA · Taxa R$ 500 ou Reembolso)",
        "oque": "Perna técnica de investimentos da ANBIMA (40 questões, 2h30). Estudo pelo ANBIMA Edu (R$ 0) + TopInvest Simulados (R$ 39,90/mês); fazer preferencialmente já dentro do banco (muitos reembolsam a taxa de R$ 500).",
        "porque": "Destrava promoção interna para Especialista de Investimentos, subindo salário fixo, PLR e bônus comercial sem precisar gastar com MBA.",
        "sai": [
            "Domínio técnico de renda fixa avançada, fundos CVM 175, derivativos e tributação",
            "Capacidade de montar e defender carteiras recomendadas",
            "Certificado C-Pro I ativo",
        ],
    },
    8: {
        "nome": "Valuation & Finanças para Empresários PJ (100% Gratuito · R$ 0)",
        "oque": "Aulas abertas oficiais de Corporate Finance e Valuation do Prof. Aswath Damodaran (NYU Stern, YouTube/site oficial — US$ 0).",
        "porque": "Usa sua base de Engenharia de Produção (UFPE) para se diferenciar no atendimento a empresários e contas PJ sem gastar um real.",
        "sai": [
            "Conversa de alto nível com empresários sobre WACC, dívida, caixa e custo de capital",
            "Avaliação prática de empresas fechadas para eventos de liquidez",
            "Diferencial analítico gratuito frente a gerentes puramente comerciais",
        ],
    },
    9: {
        "nome": "Certificação CFP® (Planejar · Somente c/ Reembolso do Banco)",
        "oque": "Certificação internacional de Planejamento Financeiro (8 módulos, 140q / 7h, taxa R$ 1.774 completa ou a partir de R$ 689 modular). Regra de caixa: só iniciar após entrar no banco e acionar bolsa/reembolso corporativo.",
        "porque": "É o padrão ouro para Especialista Sênior e Private Banking no Brasil, mas não faz sentido pesar no seu orçamento antes do salário bancário + subsídio da instituição.",
        "sai": [
            "8 módulos CFP® concluídos com subsídio do empregador",
            "Plano Financeiro Integrado aprovado",
            "Elegibilidade ao selo CFP® (com experiência PF contada no banco)",
        ],
    },
}

# Cada bloco vira semanas de até 8h sem misturar módulos.
# Estrutura: (fase_num, course_title, [(text, platform, link, hours), ...], optional_milestone_dict)
MODULES_PLAN = [
    # --- P1: CPA ANBIMA 2026 (26h | Taxa única R$ 225) ---
    (
        1,
        "1/3 · CPA ANBIMA 2026 — Correção dos 5 Erros do Simulado #1 (Gratuito · R$ 0)",
        [
            (
                "Corrigir Q24 e Q29: tributação de FIIs (20% DARF no ganho de capital, sem isenção de R$ 20k) e PGBL (IR sobre total) vs VGBL (IR sobre rendimentos).",
                "ANBIMA Edu (Gratuito · R$ 0)",
                "https://anbimaedu.com.br/",
                4,
            ),
            (
                "Corrigir Q33, Q34 e Q35: finanças comportamentais (Aversão à Perda / Efeito Disposição vs Ancoragem) e práticas vedadas (Churning vs Spoofing).",
                "ANBIMA Edu (Gratuito · R$ 0)",
                "https://anbimaedu.com.br/",
                4,
            ),
        ],
        None,
    ),
    (
        1,
        "2/3 · CPA ANBIMA 2026 — 3 Simulados Balanceados (Grátis ou R$ 39,90/mês)",
        [
            (
                "Executar Simulado Balanceado #1 (50q em 2h30, foco nas 10 questões de árvore de decisão) e revisar 100% dos erros. Pode usar simulados gratuitos ou assinatura mensal TopInvest (R$ 39,90/mês, cancelável).",
                "TopInvest Simulados (Grátis / R$ 39,90/mês)",
                "https://www.topinvest.com.br/",
                5,
            ),
            (
                "Executar Simulado Balanceado #2 (50q cronometradas) buscando >= 85% no geral e >= 80% em contextualizadas.",
                "TopInvest Simulados (Grátis / R$ 39,90/mês)",
                "https://www.topinvest.com.br/",
                5,
            ),
            (
                "Executar Simulado Balanceado #3 de validação final + revisão de ética, PLD/FT e suitability (API).",
                "ANBIMA Certificações (Gratuito · R$ 0)",
                "https://www.anbima.com.br/pt_br/educar/certificacoes/",
                4,
            ),
        ],
        None,
    ),
    (
        1,
        "3/3 · CPA ANBIMA 2026 — Prova Oficial (Taxa Única R$ 225)",
        [
            (
                "Agendar e fazer o exame oficial da Nova CPA (50 questões, 2h30, corte 70% = 35 acertos) e emitir certificado no ANBIMA Edu.",
                "ANBIMA Edu · Exame (Taxa R$ 225)",
                "https://anbimaedu.com.br/",
                4,
            ),
        ],
        {
            "role": "Certificado CPA ANBIMA 2026 (R$ 225)",
            "description": "Pré-requisito obrigatório destravado com desembolso mínimo; currículo liberado para triagem comercial em Recife.",
        },
    ),
    # --- P2: Atendimento, Vendas & Negociação 100% Gratuito (26h | R$ 0) ---
    (
        2,
        "1/4 · Sebrae — Atendimento ao Cliente (Gratuito · R$ 0 · 8h · Certificado)",
        [
            (
                "Concluir módulos 1 e 2: princípios de atendimento consultivo, geração de valor, escuta ativa e jornada do cliente.",
                "Sebrae (Gratuito · R$ 0)",
                "https://sebrae.com.br/sites/PortalSebrae/cursosonline",
                4,
            ),
            (
                "Concluir módulos finais: gestão de reclamações, fidelização, uso de CRM e emitir certificado digital Sebrae.",
                "Sebrae (Gratuito · R$ 0)",
                "https://sebrae.com.br/sites/PortalSebrae/cursosonline",
                4,
            ),
        ],
        None,
    ),
    (
        2,
        "2/4 · Sebrae — Comunicação em Vendas & Negociação (Gratuito · R$ 0 · 7h)",
        [
            (
                "Concluir 'Comunicação no Processo de Vendas para Pequenos Negócios' (abordagem empática, ciclo comercial e perfil de PMEs / conta PJ).",
                "Sebrae (Gratuito · R$ 0)",
                "https://sebrae.com.br/sites/PortalSebrae/cursosonline",
                4,
            ),
            (
                "Concluir 'Negociação para Empreendedores' (acordos ganha-ganha, condução de objeções e fechamento) e emitir certificado.",
                "Sebrae (Gratuito · R$ 0)",
                "https://sebrae.com.br/sites/PortalSebrae/cursosonline",
                3,
            ),
        ],
        None,
    ),
    (
        2,
        "3/4 · Fundação Bradesco — Atendimento ao Público & Comunicação (Gratuito · R$ 0 · 6h)",
        [
            (
                "Concluir curso de Atendimento ao Público / Postura Profissional na Escola Virtual Fundação Bradesco + avaliação final.",
                "Fundação Bradesco (Gratuito · R$ 0)",
                "https://www.ev.org.br/cursos",
                3,
            ),
            (
                "Concluir curso de Comunicação Empresarial ou Estratégia de Negócios na Escola Virtual Fundação Bradesco + certificado.",
                "Fundação Bradesco (Gratuito · R$ 0)",
                "https://www.ev.org.br/cursos",
                3,
            ),
        ],
        None,
    ),
    (
        2,
        "4/4 · FGV Online & Santander Open Academy — Negociação (Gratuito · R$ 0 · 5h)",
        [
            (
                "Concluir curso gratuito FGV: 'Aspectos Conceituais Associados ao Processo de Negociação' ou 'Empreendedorismo para o Mercado Financeiro'.",
                "FGV Online (Gratuito · R$ 0)",
                "https://educacao-executiva.fgv.br/cursos/gratuitos",
                3,
            ),
            (
                "Concluir 1 módulo curto de Negociação ou Comunicação Persuasiva no Santander Open Academy + certificado.",
                "Santander Open Academy (Gratuito · R$ 0)",
                "https://www.santanderopenacademy.com/pt_br/index.html",
                2,
            ),
        ],
        {
            "role": "Base Comercial Gratuita Concluída (R$ 0)",
            "description": "4 certificados gratuitos de peso (Sebrae, Fundação Bradesco, FGV e Santander) adicionados ao CV sem gastar nada.",
        },
    ),
    # --- P3: Produtos Bancários, Mercado & Venda Consultiva 100% Gratuito (26h | R$ 0) ---
    (
        3,
        "1/4 · ANBIMA Edu — Planejamento de Investimentos & Produtos (Gratuito · R$ 0 · 8h)",
        [
            (
                "Concluir curso gratuito 'Planejamento de Investimentos' no ANBIMA Edu (avaliação de perfil e recomendação consultiva).",
                "ANBIMA Edu (Gratuito · R$ 0)",
                "https://anbimaedu.com.br/",
                4,
            ),
            (
                "Concluir módulos gratuitos 'Mercado Financeiro de A a Z' e 'Fundos / Renda Fixa / Renda Variável' + emitir microcertificações.",
                "ANBIMA Edu (Gratuito · R$ 0)",
                "https://anbimaedu.com.br/",
                4,
            ),
        ],
        None,
    ),
    (
        3,
        "2/4 · B3 Educação — Carreira & Produtos do Mercado Financeiro (Gratuito · R$ 0 · 8h)",
        [
            (
                "Concluir 'Carreira no Mercado Financeiro' e 'Principais Características do Mercado Financeiro' no Hub B3 Educação (certificado B3).",
                "B3 Educação (Gratuito · R$ 0)",
                "https://edu.b3.com.br/",
                4,
            ),
            (
                "Concluir módulos práticos de Renda Fixa (Tesouro/CDB/LCI/LCA), FIIs e Ações no B3 Educação / Bora Investir.",
                "B3 Educação (Gratuito · R$ 0)",
                "https://edu.b3.com.br/",
                4,
            ),
        ],
        None,
    ),
    (
        3,
        "3/4 · HubSpot Academy — Inbound Sales / Vendas Consultivas (Gratuito · R$ 0 · 6h)",
        [
            (
                "Concluir curso 'Inbound Sales' (identificação de perfil, discovery consultivo antes de ofertar e condução de pipeline) + certificado gratuito.",
                "HubSpot Academy (Gratuito · R$ 0)",
                "https://academy.hubspot.com/courses/inbound-sales",
                6,
            ),
        ],
        None,
    ),
    (
        3,
        "4/4 · Banco Central — Cidadania Financeira & Crédito Consciente (Gratuito · R$ 0 · 4h)",
        [
            (
                "Concluir módulos gratuitos de finanças pessoais, economia comportamental e crédito consciente no portal do Banco Central.",
                "Banco Central do Brasil (Gratuito · R$ 0)",
                "https://www.bcb.gov.br/cidadaniafinanceira",
                4,
            ),
        ],
        {
            "role": "Trilha Gratuita de Mercado & Vendas Completa (R$ 0)",
            "description": "Certificados oficiais de ANBIMA Edu, B3 Educação, Sebrae, Bradesco, FGV e HubSpot no currículo com custo zero.",
        },
    ),
    # --- P4: Certificação C-Pro R ANBIMA (48h | Taxa única R$ 500) ---
    (
        4,
        "1/4 · C-Pro R — Módulo 1: Prospecção e Relacionamento (Grátis / R$ 39,90/mês)",
        [
            (
                "Estudar prospecção ética, construção de confiança, jornada de relacionamento e comunicação transparente no ANBIMA Edu (R$ 0).",
                "ANBIMA Edu (Gratuito · R$ 0)",
                "https://anbimaedu.com.br/",
                6,
            ),
            (
                "Resolver bateria de questões contextualizadas do Módulo 1 (simulados gratuitos ou TopInvest R$ 39,90/mês).",
                "TopInvest Simulados (R$ 39,90/mês · Opcional)",
                "https://www.topinvest.com.br/",
                4,
            ),
        ],
        None,
    ),
    (
        4,
        "2/4 · C-Pro R — Módulo 2: Análise de Informações do Cliente & API",
        [
            (
                "Dominar levantamento patrimonial, fluxo de caixa, objetivos, horizonte, tolerância a risco e regras formais de suitability (API).",
                "ANBIMA Edu (Gratuito · R$ 0)",
                "https://anbimaedu.com.br/",
                6,
            ),
            (
                "Resolver bateria de questões de desenquadramento (API vencido, recusa de perfil, termo de ciência).",
                "TopInvest Simulados (R$ 39,90/mês · Opcional)",
                "https://www.topinvest.com.br/",
                6,
            ),
        ],
        None,
    ),
    (
        4,
        "3/4 · C-Pro R — Módulo 3: Indicação de Investimentos",
        [
            (
                "Dominar indicação de renda fixa, renda variável, fundos (CVM 175), previdência (PGBL/VGBL), COE e tributação comparada.",
                "ANBIMA Edu (Gratuito · R$ 0)",
                "https://anbimaedu.com.br/",
                8,
            ),
            (
                "Resolver bateria de cases de indicação de produtos para perfis conservador, moderado e arrojado.",
                "TopInvest Simulados (R$ 39,90/mês · Opcional)",
                "https://www.topinvest.com.br/",
                6,
            ),
        ],
        None,
    ),
    (
        4,
        "4/4 · C-Pro R — Módulo 4, Árvores de Decisão & Prova Oficial (Taxa R$ 500)",
        [
            (
                "Estudar Módulo 4 (análise de portfólio e monitoramento) + 2 simulados completos (45q em 2h30: 30 contextualizadas + 15 cases/árvores).",
                "ANBIMA Certificações (Gratuito · R$ 0)",
                "https://www.anbima.com.br/pt_br/educar/certificacoes/",
                8,
            ),
            (
                "Agendar e aprovar na prova oficial C-Pro R (taxa única R$ 500) e atualizar selo no LinkedIn e CV.",
                "ANBIMA Edu · Exame (Taxa R$ 500)",
                "https://anbimaedu.com.br/",
                4,
            ),
        ],
        {
            "role": "Certificado C-Pro R ANBIMA (R$ 500)",
            "description": "Habilitação comercial completa para Varejo Alta Renda (Uniclass/Select/Prime), PJ e Cooperativas.",
        },
    ),
    # --- P5: Venda Consultiva na Prática + LIT Opcional <= R$ 129/mês (24h) ---
    (
        5,
        "1/2 · SPIN Selling, Prateleira PF/PJ & Roleplay de Objeções (Gratuito · R$ 0)",
        [
            (
                "Montar ficha de 1 página da prateleira real de agência (crédito consignado, capital de giro, consórcio, seguro vida/prestamista, PGBL/VGBL, adquirência) e estudar o método de 4 fases.",
                "Dossiê · Comercial & Produtos (R$ 0)",
                "https://pedrogouveia001.github.io/roadmap-bancario-elite/#07-comercial-relacionamento-elite",
                6,
            ),
            (
                "Executar e gravar 4 simulações de roleplay (10 min cada): cliente com CDB de banco digital, empresário PJ com crédito caro, objeção de seguro/consórcio e marcação a mercado.",
                "Dossiê · Cases Práticos (R$ 0)",
                "https://pedrogouveia001.github.io/roadmap-bancario-elite/#09-cases-praticos-simulacoes",
                8,
            ),
        ],
        None,
    ),
    (
        5,
        "2/2 · [OPCIONAL <= R$ 129/mês] Saint Paul LIT — Negociação & Vendas no Mercado Financeiro",
        [
            (
                "Opcional (só assinar se couber no caixa): cursar módulos de Técnicas de Negociação e Vendas Consultivas no LIT Onlearning (Saint Paul — planos promo ~R$ 98–129/mês). Se preferir custo zero, pular direto para o P6.",
                "Saint Paul LIT (Opcional · ~R$ 98–129/mês)",
                "https://www.lit.com.br/",
                10,
            ),
        ],
        None,
    ),
    # --- P6: Funil de Contratação em Recife (18h | R$ 0) ---
    (
        6,
        "1/3 · Reposicionamento de CV Comercial & LinkedIn Sob NDA (Gratuito · R$ 0)",
        [
            (
                "Montar CV comercial bancário de 1 página (Eng. Produção UFPE + CPA/C-Pro R + Sebrae/Bradesco/ANBIMA/B3 + portfólio no CDSID, sob NDA).",
                "Dossiê · Estratégia de Ingresso (R$ 0)",
                "https://pedrogouveia001.github.io/roadmap-bancario-elite/#08-estrategia-carreira-ingresso-global",
                4,
            ),
            (
                "Preparar 6 histórias no método STAR (meta sob pressão, stakeholder cético convencido com dados, erro corrigido, ética, aprendizado rápido, priorização).",
                "Dossiê · Estratégia de Ingresso (R$ 0)",
                "https://pedrogouveia001.github.io/roadmap-bancario-elite/#08-estrategia-carreira-ingresso-global",
                4,
            ),
        ],
        None,
    ),
    (
        6,
        "2/3 · Funil Recife — Cooperativas de Crédito (Sicredi, Sicoob, Unicred)",
        [
            (
                "Aplicar para Assistente de Negócios / Agente de Atendimento em Recife/RMR no portal do Sicredi e abordar gerentes locais no LinkedIn.",
                "Sicredi Carreiras (Gratuito)",
                "https://www.sicredi.com.br/site/carreiras/",
                3,
            ),
            (
                "Aplicar no portal do Sicoob e cadastrar perfil nas cooperativas atuantes em Pernambuco destacando perfil consultivo + CPA/C-Pro R.",
                "Sicoob Carreiras (Gratuito)",
                "https://www.sicoob.com.br/web/sicoob/trabalhe-conosco",
                3,
            ),
        ],
        None,
    ),
    (
        6,
        "3/3 · Funil Recife — Bancos Privados (Itaú, Bradesco, Santander)",
        [
            (
                "Aplicar no portal do Itaú (Agente Comercial / Assistente Alta Renda / Uniclass) e abordar gerentes de agência de Recife.",
                "Itaú Carreiras (Gratuito)",
                "https://carreiras.itau.com.br/",
                2,
            ),
            (
                "Aplicar nos portais de Bradesco e Santander (Assistente Comercial / Select / Prime / Novos Talentos) mantendo 5–10 abordagens/semana.",
                "Bradesco Carreiras (Gratuito)",
                "https://banco.bradesco/html/classic/sobre/trabalhe-conosco/index.shtm",
                2,
            ),
        ],
        {
            "role": "Ingresso Comercial em Banco / Cooperativa (Recife)",
            "description": "Entrada CLT assinada (Assistente de Negócios, Agente Comercial ou Gerente/Especialista Jr.) gastando apenas as taxas ANBIMA.",
        },
    ),
    # --- P7: Certificação C-Pro I ANBIMA (54h | Taxa R$ 500 ou reembolso banco) ---
    (
        7,
        "1/3 · C-Pro I — Produtos Complexos, Fundos & Derivativos (ANBIMA Edu · R$ 0)",
        [
            (
                "Estudar renda fixa avançada (marcação a mercado, duration, crédito privado), fundos estruturados (CVM 175) e derivativos.",
                "ANBIMA Edu (Gratuito · R$ 0)",
                "https://anbimaedu.com.br/",
                16,
            ),
        ],
        None,
    ),
    (
        7,
        "2/3 · C-Pro I — Carteiras, Risco & Tributação (Grátis / TopInvest R$ 39,90/mês)",
        [
            (
                "Dominar alocação estratégica/tática, medidas de risco/retorno (Sharpe, Beta, VaR), tributação onshore/offshore e previdência avançada.",
                "TopInvest Simulados (R$ 39,90/mês · Opcional)",
                "https://www.topinvest.com.br/",
                16,
            ),
        ],
        None,
    ),
    (
        7,
        "3/3 · C-Pro I — Simulados & Prova Oficial (Taxa R$ 500 — Buscar Reembolso Banco)",
        [
            (
                "Executar 4 simulados completos (40 questões em 2h30) com foco técnico >= 85% e revisar cálculo financeiro na HP-12C.",
                "ANBIMA Certificações (Gratuito · R$ 0)",
                "https://www.anbima.com.br/pt_br/educar/certificacoes/",
                16,
            ),
            (
                "Agendar e aprovar na prova oficial C-Pro I (taxa R$ 500 — solicitar reembolso se já estiver no banco).",
                "ANBIMA Edu · Exame (Taxa R$ 500)",
                "https://anbimaedu.com.br/",
                6,
            ),
        ],
        {
            "role": "Certificado C-Pro I ANBIMA",
            "description": "Qualificação técnica avançada concluída: habilita promoção a Especialista de Investimentos.",
        },
    ),
    # --- P8: Valuation para Empresários PJ (30h | 100% Gratuito R$ 0) ---
    (
        8,
        "1/2 · Aswath Damodaran (NYU Stern) — Corporate Finance (Gratuito · R$ 0 · 16h)",
        [
            (
                "Estudar Corporate Finance (custo de capital, WACC, estrutura de dívida e dividendos) para conversar de igual para igual com empresários PJ.",
                "NYU Stern · Damodaran (Gratuito · R$ 0)",
                "https://pages.stern.nyu.edu/~adamodar/",
                16,
            ),
        ],
        None,
    ),
    (
        8,
        "2/2 · Aswath Damodaran (NYU Stern) — Valuation (Gratuito · R$ 0 · 14h)",
        [
            (
                "Estudar Valuation (DCF, múltiplos e avaliação de empresas fechadas) para atuar em eventos de liquidez e captação PJ/Alta Renda.",
                "NYU Stern · Damodaran (Gratuito · R$ 0)",
                "https://pages.stern.nyu.edu/~adamodar/",
                14,
            ),
        ],
        None,
    ),
    # --- P9: Certificação CFP® Planejar (120h | SOMENTE COM REEMBOLSO DO BANCO) ---
    (
        9,
        "1/3 · CFP® Bloco 1 — Planejamento, Gestão, Investimentos, Aposentadoria e Ética (Só c/ Bolsa Banco)",
        [
            (
                "Apenas após entrar no banco e aprovar subsídio corporativo: estudar Módulos 1, 2, 3, 4 e 8 (aproveitando base da C-Pro I).",
                "Planejar · CFP® (Somente c/ Reembolso Banco)",
                "https://www.planejar.org.br/",
                48,
            ),
        ],
        None,
    ),
    (
        9,
        "2/3 · CFP® Bloco 2 — Riscos/Seguros, Fiscal e Sucessório (Só c/ Bolsa Banco)",
        [
            (
                "Estudar Módulos 5, 6 e 7 (Gestão de Riscos/Seguros, Planejamento Fiscal PF/PJ e Sucessório: ITCMD, holdings, previdência).",
                "Planejar · CFP® (Somente c/ Reembolso Banco)",
                "https://www.planejar.org.br/",
                48,
            ),
        ],
        None,
    ),
    (
        9,
        "3/3 · CFP® — Simulados, Plano Integrado & Prova Oficial (Reembolso Banco)",
        [
            (
                "Rodar simulados (140q / 7h), realizar prova oficial (R$ 1.774 completa ou a partir de R$ 689 modular — custeada pelo banco) e entregar Plano Integrado.",
                "Planejar · Exame CFP® (Reembolso Banco)",
                "https://www.planejar.org.br/",
                24,
            ),
        ],
        {
            "role": "Planejador Financeiro CFP® (Com Bolsa do Banco)",
            "description": "Padrão ouro do Brasil para Especialista Sênior e Private Banking sem comprometer seu caixa pessoal.",
        },
    ),
]


def split_task(text: str, platform: str, link: str, hours: int, course: str, cap: int = 8) -> list[dict]:
    """Divide tarefas acima de `cap` horas em blocos sequenciais de até `cap`h."""
    chunks = []
    remaining = hours
    while remaining > 0:
        h = min(cap, remaining)
        chunks.append(
            {
                "text": text,
                "platform": platform,
                "link": link,
                "hours": h,
                "course": course,
                "completed": False,
            }
        )
        remaining -= h
    return chunks


def level_for_fase(fase_num: int) -> str:
    for lvl, spec in LEVELS.items():
        if fase_num in spec["pilares"]:
            return lvl
    raise ValueError(f"Módulo {fase_num} sem nível definido")


def build() -> None:
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    weeks: list[dict] = []
    week_id = 0

    for fase_num, course_title, raw_tasks, milestone in MODULES_PLAN:
        fase = f"fase{fase_num}"
        fase_label = f"Módulo {fase_num}: {INTROS[fase_num]['nome']}"
        nivel = level_for_fase(fase_num)

        expanded: list[dict] = []
        for text, platform, link, hours in raw_tasks:
            expanded.extend(split_task(text, platform, link, hours, course_title, cap=8))

        course_weeks: list[dict] = []
        cur_tasks: list[dict] = []
        cur_hours = 0

        def flush() -> None:
            nonlocal week_id, cur_tasks, cur_hours
            if not cur_tasks:
                return
            week_id += 1
            for idx, t in enumerate(cur_tasks, start=1):
                t["id"] = f"{week_id}_{idx}"
            course_weeks.append(
                {
                    "id": week_id,
                    "fase": fase,
                    "faseLabel": fase_label,
                    "title": course_title,
                    "nivel": nivel,
                    "tasks": cur_tasks,
                }
            )
            cur_tasks = []
            cur_hours = 0

        for task in expanded:
            if cur_tasks and cur_hours + task["hours"] > 8:
                flush()
            cur_tasks.append(task)
            cur_hours += task["hours"]
        flush()

        if milestone and course_weeks:
            course_weeks[-1]["marketMilestone"] = milestone

        weeks.extend(course_weeks)

    route_payload = {
        "intros": {str(k): v for k, v in INTROS.items()},
        "levels": LEVELS,
    }

    (DATA_DIR / "comercial_weeks.json").write_text(
        json.dumps(weeks, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    (DATA_DIR / "comercial_route.json").write_text(
        json.dumps(route_payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )

    total_hours = sum(t["hours"] for w in weeks for t in w["tasks"])
    total_tasks = sum(len(w["tasks"]) for w in weeks)
    print(f"Gerado comercial_weeks.json: {len(weeks)} semanas, {total_tasks} tarefas, {total_hours}h.")


if __name__ == "__main__":
    build()
