# -*- coding: utf-8 -*-
"""Gera data/comercial_weeks.json e data/comercial_route.json de forma determinística.

Plano de estudos focado em VENDAS CONSULTIVAS + GESTÃO COMERCIAL/DE PESSOAS + PESO NO CV BANCÁRIO (BR + Inglês):
- Prioridade absoluta para cursos 100% gratuitos com certificado (The Forage — Bank of America/PNC/Citi/J.P. Morgan,
  HubSpot Academy, Salesforce Trailhead, Sebrae, FGV, Fundação Bradesco, ENAP, ANBIMA Edu, B3 Educação, BCB)
- Cursos internacionais de elite no Coursera (Michigan, Yale, Wharton, Salesforce) via Financial Aid/Audit (R$ 0)
  ou Coursera Plus (~R$ 179/mês mensal / ~R$ 102/mês anual — dentro do teto de R$ 200/mês)
- Certificações comerciais obrigatórias: CPA (R$ 225) + C-Pro R (R$ 500) = R$ 725 total
"""
from __future__ import annotations

import json
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"

LEVELS = {
    "base": {
        "nome": "Base Vendas & CPA",
        "pilares": [1, 2],
        "meta": "Aprovar na CPA (R$ 225) + concluir base gratuita de atendimento, experiência do cliente e vendas (R$ 0)",
    },
    "pleno": {
        "nome": "CRM, Forage & C-Pro R",
        "pilares": [3, 4, 5],
        "meta": "Dominar CRM (HubSpot/Salesforce), fechar simulações Forage (BofA/PNC/Citi/JPM) e aprovar na C-Pro R (R$ 500)",
    },
    "senior": {
        "nome": "Gestão, Liderança & Negociação",
        "pilares": [6, 7],
        "meta": "Gestão comercial/equipes (Sebrae/HubSpot/ENAP/Bradesco) + Negociação (Michigan/Yale) e roleplay SPIN",
    },
    "staff": {
        "nome": "Finanças PJ, Excel & Ingresso",
        "pilares": [8, 9],
        "meta": "Wharton/Yale/ANBIMA/B3 para clientes PJ + 2 projetos Excel no portfólio + funil ativo em Recife",
    },
}

INTROS = {
    1: {
        "nome": "Certificação CPA (ANBIMA 2026 · Taxa R$ 225)",
        "oque": "Porta regulatória obrigatória do modelo ANBIMA 2026 (50 questões: 40 contextualizadas + 10 árvores de decisão, 2h30, corte 70%). Estudo gratuito no ANBIMA Edu + simulados opcionais (TopInvest R$ 39,90/mês).",
        "porque": "Sem a CPA ativa, seu currículo não passa da triagem automática nos bancos privados e cooperativas em Recife. Como você já bateu 45/50 (90%) no Simulado #1, feche rápido os 5 erros e tire a prova do caminho.",
        "sai": [
            "5 erros do Simulado #1 corrigidos (FIIs, PGBL/VGBL, finanças comportamentais, ética)",
            "3 simulados balanceados >= 85% em tempo real de prova",
            "Certificado CPA ANBIMA ativo gastando apenas a taxa oficial (R$ 225)",
        ],
    },
    2: {
        "nome": "Atendimento, Experiência do Cliente & Vendas BR (Gratuito · R$ 0)",
        "oque": "Fundação prática de vendas e atendimento com 3 instituições reconhecidas pelo RH brasileiro: Sebrae, FGV Online e Fundação Bradesco — 100% gratuito com certificados/declarações.",
        "porque": "Constrói vocabulário comercial real (escuta ativa, jornada do cliente, administração de vendas, negociação básica) gastando R$ 0 e adicionando marcas que o recrutador local reconhece de imediato.",
        "sai": [
            "Certificados gratuitos do Sebrae em Atendimento, Comunicação em Vendas e Negociação",
            "Declarações FGV em Administração de Vendas e Experiência do Cliente",
            "Certificados Fundação Bradesco em Atendimento ao Público e Comunicação Empresarial",
        ],
    },
    3: {
        "nome": "Venda Consultiva, CRM & Operação Comercial (HubSpot + Salesforce)",
        "oque": "Certificações internacionais gratuitas da HubSpot Academy + badges práticos no Salesforce Trailhead + formação Salesforce Sales Operations / SDR no Coursera (Financial Aid R$ 0 ou Coursera Plus ~R$ 179/mês).",
        "porque": "Itaú, Bradesco, Santander e grandes cooperativas operam metas e carteiras em CRM (especialmente Salesforce). Provar domínio de CRM + operação de pipeline em inglês te destaca drasticamente na triagem.",
        "sai": [
            "Certificados HubSpot Academy (Inbound Sales + Frictionless Sales — R$ 0)",
            "Badges práticos de CRM, Contas e Pipeline no Salesforce Trailhead (R$ 0)",
            "Certificado profissional Salesforce (Sales Operations ou SDR) via Coursera",
        ],
    },
    4: {
        "nome": "Simulações Práticas de Grandes Bancos — The Forage (Gratuito · R$ 0)",
        "oque": "Simulações de trabalho real (2h a 6h cada) criadas oficialmente por Bank of America, PNC Bank, Citi e J.P. Morgan na plataforma The Forage — 100% gratuitas, em inglês e com certificado oficial do banco.",
        "porque": "Matam a principal objeção de quem entra de fora ('nunca trabalhou em banco'), provam inglês profissional na prática e colocam 4 nomes globais de bancos no seu currículo sem gastar um centavo.",
        "sai": [
            "Certificado Bank of America (Private Bank — relacionamento com clientes alta renda)",
            "Certificado PNC Bank (Relationship Manager atendendo pequenas empresas PJ)",
            "Certificados Citi (Personal/Institutional Banking) e J.P. Morgan (Excel/Banking)",
        ],
    },
    5: {
        "nome": "Certificação C-Pro R (ANBIMA — Relacionamento · Taxa R$ 500)",
        "oque": "Certificação comercial da nova trilha em Y da ANBIMA (45 questões: 30 contextualizadas + 15 cases/árvores de decisão, 2h30). Estudo pelo ANBIMA Edu (R$ 0) + TopInvest Simulados opcional (R$ 39,90/mês).",
        "porque": "É a certificação feita exatamente para quem quer atuar em vendas e gestão de carteira em bancos (Gerente de Relacionamento PF/PJ, Assistente Alta Renda, Cooperativas).",
        "sai": [
            "4 módulos oficiais dominados (prospecção, análise do cliente/API, indicação e monitoramento)",
            "Alta precisão nos 15 cases e árvores de decisão de suitability",
            "Certificado C-Pro R ativo no currículo",
        ],
    },
    6: {
        "nome": "Gestão Comercial, Metas, Equipes & Liderança (Gratuito · R$ 0)",
        "oque": "Núcleo de gestão comercial e pessoas com cursos gratuitos de Sebrae, HubSpot Academy (Sales Management), ENAP (EV.G) e Fundação Bradesco.",
        "porque": "No banco, você gere uma carteira e metas (forecast, indicadores, priorização e trabalho em equipe). Esse módulo constrói repertório de gestor comercial desde o primeiro dia.",
        "sai": [
            "Gestão de metas, indicadores, forecast e coaching (Sebrae + HubSpot Sales Management)",
            "Liderança, Gestão de Equipes e Comunicação Assertiva (ENAP + Sebrae)",
            "Estratégia de Negócios e fundamentos de administração (Fundação Bradesco)",
        ],
    },
    7: {
        "nome": "Negociação de Elite (Michigan / Yale) & Roleplay Comercial",
        "oque": "Os dois cursos de negociação mais respeitados do Coursera — University of Michigan (George Siedel) e Yale University — (Financial Aid/Audit R$ 0 ou Coursera Plus <= R$ 179/mês) + FGV/Santander + 4 roleplays gravados.",
        "porque": "Eleva sua capacidade de conduzir reuniões difíceis, defender taxa/margem sem ceder preço fácil e brilhar nas simulações de venda das entrevistas bancárias — com chancelas de Michigan e Yale no CV.",
        "sai": [
            "Certificado University of Michigan — Successful Negotiation (estratégia, objeções e fechamento)",
            "Base de negociação analítica de Yale + Processo de Negociação FGV/Santander",
            "4 roleplays comerciais bancários gravados e revisados (SPIN Selling + gestão de carteira ABC)",
        ],
    },
    8: {
        "nome": "Finanças Corporativas & Mercado p/ Vender PJ/Alta Renda (Wharton / Yale / B3)",
        "oque": "Wharton (Corporate Finance + Financial Modeling) e Yale (Financial Markets — Robert Shiller) via Coursera (Financial Aid/Audit R$ 0 ou Plus) + microcertificações gratuitas de ANBIMA Edu, B3 Educação, Sebrae e Banco Central.",
        "porque": "Em Recife, cooperativas e gerências PJ/Alta Renda valorizam quem consegue ler o caixa do empresário e explicar produtos com autoridade — sem precisar de MBA caro.",
        "sai": [
            "Wharton Corporate Finance & modelagem de fluxo de caixa/risco em Excel para clientes PJ",
            "Yale Financial Markets + microcertificações ANBIMA Edu e B3 Educação",
            "Guia de bolso da prateleira PF/PJ (crédito, giro, consórcio, seguros, previdência, adquirência)",
        ],
    },
    9: {
        "nome": "Portfólio Excel Comercial, CV (BR/EN) & Funil Recife (Gratuito · R$ 0)",
        "oque": "Construção de 2 entregas práticas em Excel voltadas a metas/carteira, reposicionamento do CV sob NDA (destacando Eng. Produção UFPE + ANBIMA + Forage + Coursera + Vendas/Gestão) e funil semanal em Recife.",
        "porque": "Mostrar na entrevista que você já controla carteira ABC, funil de vendas e rentabilidade líquida no Excel + abordar diretamente gerentes de Sicredi, Sicoob, Itaú, Bradesco e Santander em Recife multiplica sua conversão.",
        "sai": [
            "2 projetos práticos em Excel no portfólio (Simulador Pós-IR + Dashboard Carteira ABC & Funil)",
            "CV comercial/gestão de 1 página sob NDA + 6 histórias STAR treinadas",
            "Funil semanal ativo em cooperativas e bancos privados de Recife até assinar CLT",
        ],
    },
}

# Cada bloco vira semanas de até 8h sem misturar módulos.
# Estrutura: (fase_num, course_title, [(text, platform, link, hours), ...], optional_milestone_dict)
MODULES_PLAN = [
    # --- P1: CPA ANBIMA 2026 (24h | Taxa única R$ 225) ---
    (
        1,
        "1/3 · CPA ANBIMA 2026 — Correção dos 5 Erros do Simulado #1 (Gratuito · R$ 0)",
        [
            (
                "Corrigir Q24 e Q29: tributação de FIIs (20% DARF no ganho de capital, sem isenção R$ 20k) e PGBL (IR sobre total) vs VGBL (IR sobre rendimentos).",
                "ANBIMA Edu (Gratuito · R$ 0)",
                "https://anbimaedu.com.br/",
                3,
            ),
            (
                "Corrigir Q33, Q34 e Q35: finanças comportamentais (Aversão à Perda / Efeito Disposição vs Ancoragem) e práticas vedadas (Churning vs Spoofing).",
                "ANBIMA Edu (Gratuito · R$ 0)",
                "https://anbimaedu.com.br/",
                3,
            ),
        ],
        None,
    ),
    (
        1,
        "2/3 · CPA ANBIMA 2026 — 3 Simulados Balanceados (Grátis ou R$ 39,90/mês)",
        [
            (
                "Executar Simulado Balanceado #1 (50q em 2h30, foco nas 10 questões de árvore de decisão) e revisar 100% dos erros.",
                "TopInvest Simulados (Grátis / R$ 39,90/mês)",
                "https://www.topinvest.com.br/",
                5,
            ),
            (
                "Executar Simulado Balanceado #2 (50q cronometradas) buscando >= 85% geral e >= 80% em contextualizadas.",
                "TopInvest Simulados (Grátis / R$ 39,90/mês)",
                "https://www.topinvest.com.br/",
                5,
            ),
            (
                "Executar Simulado Balanceado #3 de validação final + revisão de ética, PLD/FT e API (suitability).",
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
                "Agendar e fazer a prova oficial da Nova CPA (50q, 2h30, corte 70% = 35 acertos) e emitir certificado no ANBIMA Edu.",
                "ANBIMA Edu · Exame (Taxa R$ 225)",
                "https://anbimaedu.com.br/",
                4,
            ),
        ],
        {
            "role": "Certificado CPA ANBIMA 2026 (R$ 225)",
            "description": "Barreira regulatória de entrada destravada; currículo liberado para triagem comercial em Recife.",
        },
    ),
    # --- P2: Atendimento, Experiência do Cliente & Vendas BR (28h | 100% Gratuito R$ 0) ---
    (
        2,
        "1/4 · Sebrae — Atendimento ao Cliente (Gratuito · R$ 0 · 8h · Certificado)",
        [
            (
                "Concluir módulos 1 e 2: princípios do atendimento consultivo, geração de valor, escuta ativa e jornada do cliente.",
                "Sebrae (Gratuito · R$ 0)",
                "https://sebrae.com.br/sites/PortalSebrae/cursosonline",
                4,
            ),
            (
                "Concluir módulos finais: gestão de reclamações, fidelização, relacionamento digital e emitir certificado Sebrae.",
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
                "Concluir 'Comunicação no Processo de Vendas para Pequenos Negócios' (abordagem empática, ciclo comercial e perfil PME/PJ).",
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
        "3/4 · FGV Online — Administração de Vendas & Experiência do Cliente (Gratuito · R$ 0 · 7h)",
        [
            (
                "Concluir 'Administração de Vendas: Conceitos Iniciais' (alinhamento comercial, estratégia competitiva e cultura de vendas) + pós-teste FGV.",
                "FGV Online (Gratuito · R$ 0)",
                "https://educacao-executiva.fgv.br/cursos/gratuitos",
                4,
            ),
            (
                "Concluir 'Fundamentos da Experiência do Cliente' (jornada de relacionamento, retenção e satisfação de longo prazo) + declaração FGV.",
                "FGV Online (Gratuito · R$ 0)",
                "https://educacao-executiva.fgv.br/cursos/gratuitos",
                3,
            ),
        ],
        None,
    ),
    (
        2,
        "4/4 · Fundação Bradesco — Atendimento ao Público & Comunicação Empresarial (Gratuito · R$ 0 · 6h)",
        [
            (
                "Concluir curso de Atendimento ao Público / Postura Profissional na Escola Virtual Fundação Bradesco + prova.",
                "Fundação Bradesco (Gratuito · R$ 0)",
                "https://www.ev.org.br/cursos",
                3,
            ),
            (
                "Concluir curso de Comunicação Empresarial na Escola Virtual Fundação Bradesco e emitir certificado.",
                "Fundação Bradesco (Gratuito · R$ 0)",
                "https://www.ev.org.br/cursos",
                3,
            ),
        ],
        {
            "role": "Base Comercial BR Concluída (R$ 0)",
            "description": "Certificados de Sebrae, FGV e Fundação Bradesco em vendas, atendimento e experiência do cliente sem gastar nada.",
        },
    ),
    # --- P3: Venda Consultiva, CRM & Operação Comercial (28h | HubSpot + Salesforce) ---
    (
        3,
        "1/4 · HubSpot Academy — Inbound Sales / Vendas Consultivas (Gratuito · R$ 0 · 6h · EN)",
        [
            (
                "Concluir certificação internacional 'Inbound Sales' (qualificação, discovery consultivo antes de ofertar, condução de reunião e fechamento).",
                "HubSpot Academy (Gratuito · R$ 0)",
                "https://academy.hubspot.com/courses/inbound-sales",
                6,
            ),
        ],
        None,
    ),
    (
        3,
        "2/4 · HubSpot Academy — Frictionless Sales / Funil & Metas (Gratuito · R$ 0 · 4h · EN)",
        [
            (
                "Concluir 'Frictionless Sales' (eliminação de atrito no funil comercial, rotina produtiva de vendas e alinhamento de metas) + certificado.",
                "HubSpot Academy (Gratuito · R$ 0)",
                "https://academy.hubspot.com/courses/frictionless-sales",
                4,
            ),
        ],
        None,
    ),
    (
        3,
        "3/4 · Salesforce Trailhead — CRM & Gestão de Carteira de Clientes (Gratuito · R$ 0 · 6h · EN)",
        [
            (
                "Completar trilha gratuita de CRM, Gestão de Contas, Oportunidades e Pipeline no Salesforce Trailhead (CRM real dos grandes bancos) + badges.",
                "Salesforce Trailhead (Gratuito · R$ 0)",
                "https://trailhead.salesforce.com/",
                6,
            ),
        ],
        None,
    ),
    (
        3,
        "4/4 · Coursera · Salesforce — Sales Operations / SDR Certificate (Financial Aid R$ 0 ou Plus <= R$ 179/mês · EN)",
        [
            (
                "Cursar módulos centrais de 'Salesforce Sales Operations' (métricas de funil, CRM, previsão de vendas e gestão comercial) — usar Audit/Financial Aid (R$ 0) ou Coursera Plus.",
                "Coursera · Salesforce (Aid R$ 0 / Plus ~R$ 179/mês)",
                "https://www.coursera.org/professional-certificates/salesforce-sales-operations",
                6,
            ),
            (
                "Complementar com módulos de prospecção ativa e qualificação do 'Salesforce Sales Development Representative (SDR)' + emitir certificado.",
                "Coursera · Salesforce (Aid R$ 0 / Plus ~R$ 179/mês)",
                "https://www.coursera.org/professional-certificates/sales-development-representative",
                6,
            ),
        ],
        {
            "role": "Domínio de Venda Consultiva & CRM Global",
            "description": "Certificados HubSpot + badges Salesforce Trailhead + formação Salesforce Coursera comprovando inglês e domínio de CRM.",
        },
    ),
    # --- P4: Simulações Práticas Oficiais de Grandes Bancos — The Forage (16h | 100% Gratuito R$ 0) ---
    (
        4,
        "1/4 · Bank of America — The Private Bank Job Simulation (Gratuito · R$ 0 · 3h · EN)",
        [
            (
                "Concluir simulação oficial do Bank of America no Forage (relacionamento alta renda, preparação de reunião e estratégia patrimonial) + certificado oficial.",
                "The Forage · Bank of America (Gratuito · R$ 0)",
                "https://www.theforage.com/simulations/bank-of-america/private-bank-job-simulation",
                3,
            ),
        ],
        None,
    ),
    (
        4,
        "2/4 · PNC Bank — Banking: Building Career Skills / Relationship Manager PJ (Gratuito · R$ 0 · 4h · EN)",
        [
            (
                "Concluir simulação do PNC Bank no catálogo Banking do Forage (papel de Relationship Manager atendendo PMEs, fluxo de caixa e gestão de risco de carteira) + certificado.",
                "The Forage · PNC Bank (Gratuito · R$ 0)",
                "https://www.theforage.com/simulations?careers=finance-banking",
                4,
            ),
        ],
        None,
    ),
    (
        4,
        "3/4 · Citi — Personal / Institutional Banking Job Simulation (Gratuito · R$ 0 · 5h · EN)",
        [
            (
                "Concluir simulação do Citi no Forage (análise de base de clientes, necessidades de mercado e estruturação de proposta comercial em Excel/PPT) + certificado.",
                "The Forage · Citi (Gratuito · R$ 0)",
                "https://www.theforage.com/simulations?careers=finance-banking",
                5,
            ),
        ],
        None,
    ),
    (
        4,
        "4/4 · J.P. Morgan Chase — Excel Skills / Banking Job Simulation (Gratuito · R$ 0 · 4h · EN)",
        [
            (
                "Concluir simulação prática do J.P. Morgan no Forage (Excel financeiro aplicado a banco e análise de clientes) + adicionar os 4 certificados Forage no CV e LinkedIn.",
                "The Forage · J.P. Morgan (Gratuito · R$ 0)",
                "https://www.theforage.com/simulations?careers=finance-banking",
                4,
            ),
        ],
        {
            "role": "4 Simulações Práticas de Bancos Globais no CV (R$ 0)",
            "description": "Bank of America, PNC Bank (PJ), Citi e J.P. Morgan concluídos no Forage — quebra a barreira de 'zero experiência bancária'.",
        },
    ),
    # --- P5: Certificação C-Pro R ANBIMA (48h | Taxa única R$ 500) ---
    (
        5,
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
        5,
        "2/4 · C-Pro R — Módulo 2: Análise de Informações do Cliente & API",
        [
            (
                "Dominar levantamento patrimonial, fluxo de caixa, objetivos, tolerância a risco e regras formais de suitability (API).",
                "ANBIMA Edu (Gratuito · R$ 0)",
                "https://anbimaedu.com.br/",
                6,
            ),
            (
                "Resolver bateria de questões de desenquadramento, recusa de perfil e termo de ciência.",
                "TopInvest Simulados (R$ 39,90/mês · Opcional)",
                "https://www.topinvest.com.br/",
                6,
            ),
        ],
        None,
    ),
    (
        5,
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
        5,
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
            "description": "Habilitação comercial completa para Gerente de Relacionamento PF/PJ, Assistente Alta Renda e Cooperativas.",
        },
    ),
    # --- P6: Gestão Comercial, Metas, Equipes & Liderança (30h | 100% Gratuito R$ 0) ---
    (
        6,
        "1/4 · Sebrae — Gestão de Equipe de Vendas & Gestão de Pessoas (Gratuito · R$ 0 · 10h)",
        [
            (
                "Concluir 'Gestão de Equipe de Vendas' no Sebrae (definição de metas, indicadores comerciais, acompanhamento de resultados e motivação).",
                "Sebrae (Gratuito · R$ 0)",
                "https://sebrae.com.br/sites/PortalSebrae/cursosonline",
                5,
            ),
            (
                "Concluir 'Gestão de Pessoas' / 'Liderar para Crescer' no Sebrae (feedback, delegação, clima e performance) + certificados.",
                "Sebrae (Gratuito · R$ 0)",
                "https://sebrae.com.br/sites/PortalSebrae/cursosonline",
                5,
            ),
        ],
        None,
    ),
    (
        6,
        "2/4 · HubSpot Academy — Sales Management Training (Gratuito · R$ 0 · 6h · EN)",
        [
            (
                "Concluir certificação 'Sales Management Training' (gestão de processo comercial, forecast de metas, coaching de vendas e métricas de conversão).",
                "HubSpot Academy (Gratuito · R$ 0)",
                "https://academy.hubspot.com/courses/sales-management",
                6,
            ),
        ],
        None,
    ),
    (
        6,
        "3/4 · ENAP (EV.G) — Liderança, Gestão de Equipes & Comunicação Assertiva (Gratuito · R$ 0 · 8h)",
        [
            (
                "Concluir curso de Liderança e Gestão de Equipes na Escola Virtual de Governo (ENAP) + certificado gratuito.",
                "ENAP · EV.G (Gratuito · R$ 0)",
                "https://www.escolavirtual.gov.br/",
                4,
            ),
            (
                "Concluir curso de Comunicação Assertiva e Gestão de Conflitos na ENAP (EV.G) + certificado gratuito.",
                "ENAP · EV.G (Gratuito · R$ 0)",
                "https://www.escolavirtual.gov.br/",
                4,
            ),
        ],
        None,
    ),
    (
        6,
        "4/4 · Fundação Bradesco — Estratégia de Negócios & Administração (Gratuito · R$ 0 · 6h)",
        [
            (
                "Concluir 'Estratégia de Negócios' na Escola Virtual Fundação Bradesco + certificado.",
                "Fundação Bradesco (Gratuito · R$ 0)",
                "https://www.ev.org.br/cursos",
                3,
            ),
            (
                "Concluir 'Introdução à Administração' ou 'Fundamentos de Gestão de Projetos' na Fundação Bradesco + certificado.",
                "Fundação Bradesco (Gratuito · R$ 0)",
                "https://www.ev.org.br/cursos",
                3,
            ),
        ],
        {
            "role": "Trilha de Gestão Comercial & Liderança Concluída (R$ 0)",
            "description": "Base sólida de gestão de metas, indicadores, pessoas e estratégia (Sebrae, HubSpot, ENAP e Fundação Bradesco).",
        },
    ),
    # --- P7: Negociação de Elite (Michigan / Yale) & Roleplay Comercial (32h) ---
    (
        7,
        "1/4 · University of Michigan — Successful Negotiation (Coursera · Aid R$ 0 / Plus · 10h · EN)",
        [
            (
                "Concluir módulos 1 a 4 (preparação, BATNA, táticas de barganha, psicologia da negociação e fechamento) — solicitar Financial Aid (R$ 0) ou usar Coursera Plus.",
                "Coursera · Univ. of Michigan (Aid R$ 0 / Plus)",
                "https://www.coursera.org/learn/negotiation-skills",
                6,
            ),
            (
                "Concluir módulos finais, avaliação prática e emitir certificado oficial da University of Michigan.",
                "Coursera · Univ. of Michigan (Aid R$ 0 / Plus)",
                "https://www.coursera.org/learn/negotiation-skills",
                4,
            ),
        ],
        None,
    ),
    (
        7,
        "2/4 · Yale University — Introduction to Negotiation: A Strategic Playbook (Coursera · 8h · EN)",
        [
            (
                "Concluir playbook analítico de negociação de Yale (criação de valor, divisão de ganhos e negociação baseada em princípios) via Audit/Financial Aid (R$ 0) ou Coursera Plus.",
                "Coursera · Yale (Aid R$ 0 / Plus)",
                "https://www.coursera.org/learn/negotiation",
                8,
            ),
        ],
        None,
    ),
    (
        7,
        "3/4 · FGV Online & Santander Open Academy — Negociação & Processos (Gratuito · R$ 0 · 6h)",
        [
            (
                "Concluir na FGV Online: 'Aspectos Conceituais Associados ao Processo de Negociação' + 'Fundamentos de Gestão por Processos'.",
                "FGV Online (Gratuito · R$ 0)",
                "https://educacao-executiva.fgv.br/cursos/gratuitos",
                3,
            ),
            (
                "Concluir módulo de Negociação / Comunicação Persuasiva no Santander Open Academy + certificado.",
                "Santander Open Academy (Gratuito · R$ 0)",
                "https://www.santanderopenacademy.com/pt_br/index.html",
                3,
            ),
        ],
        None,
    ),
    (
        7,
        "4/4 · SPIN Selling, Gestão de Carteira ABC & 4 Roleplays Gravados (Gratuito · R$ 0 · 8h)",
        [
            (
                "Dominar métricas reais de gestão de carteira (NNM, ROA, Principalidade, segmentação ABC) e método de reunião consultiva em 4 fases (SPIN).",
                "Dossiê · Comercial & CRM (Gratuito · R$ 0)",
                "https://pedrogouveia001.github.io/roadmap-bancario-elite/#07-comercial-relacionamento-elite",
                4,
            ),
            (
                "Gravar e revisar 4 simulações de roleplay (10 min cada): CDB de banco digital, empresário PJ com crédito caro, objeção de seguro/consórcio e queda de mercado.",
                "Dossiê · Cases Práticos (Gratuito · R$ 0)",
                "https://pedrogouveia001.github.io/roadmap-bancario-elite/#09-cases-praticos-simulacoes",
                4,
            ),
        ],
        {
            "role": "Domínio de Negociação Internacional & Roleplay Bancário",
            "description": "University of Michigan + Yale + FGV + 4 roleplays práticos gravados — pronto para qualquer dinâmica comercial.",
        },
    ),
    # --- P8: Finanças Corporativas & Mercado p/ Vender PJ/Alta Renda (26h) ---
    (
        8,
        "1/3 · Wharton (UPenn) — Corporate Finance & Financial Modeling (Coursera · 12h · EN)",
        [
            (
                "Concluir 'Introduction to Corporate Finance' de Wharton (valor do dinheiro no tempo, risco-retorno e orçamento de capital para conversar com clientes PJ).",
                "Coursera · Wharton (Aid R$ 0 / Plus)",
                "https://www.coursera.org/learn/wharton-finance",
                6,
            ),
            (
                "Fazer módulos práticos de fluxo de caixa e análise de risco em Excel na 'Wharton Business and Financial Modeling Specialization' (Audit/Aid R$ 0 ou Plus).",
                "Coursera · Wharton (Aid R$ 0 / Plus)",
                "https://www.coursera.org/specializations/wharton-business-financial-modeling",
                6,
            ),
        ],
        None,
    ),
    (
        8,
        "2/3 · Yale University — Financial Markets (Prof. Robert Shiller · Coursera · 6h · EN)",
        [
            (
                "Concluir blocos principais de 'Financial Markets' (bancos, seguros, gestão de risco, finanças comportamentais e mercados globais) via Audit/Aid R$ 0 ou Plus.",
                "Coursera · Yale (Aid R$ 0 / Plus)",
                "https://www.coursera.org/learn/financial-markets-global",
                6,
            ),
        ],
        None,
    ),
    (
        8,
        "3/3 · ANBIMA Edu + B3 Educação + BCB + Sebrae PJ (Gratuito · R$ 0 · 8h)",
        [
            (
                "Emitir microcertificações gratuitas no ANBIMA Edu ('Planejamento de Investimentos') e B3 Educação ('Carreira e Produtos do Mercado Financeiro').",
                "ANBIMA Edu & B3 Educação (Gratuito · R$ 0)",
                "https://edu.b3.com.br/",
                4,
            ),
            (
                "Concluir módulo de Fluxo de Caixa PJ (Sebrae) + Cidadania Financeira (BCB) e montar ficha de 1 página da prateleira PF/PJ (consignado, giro, consórcio, seguros, PGBL/VGBL, adquirência).",
                "Banco Central & Sebrae (Gratuito · R$ 0)",
                "https://www.bcb.gov.br/cidadaniafinanceira",
                4,
            ),
        ],
        {
            "role": "Base Financeira Internacional & Prateleira PF/PJ",
            "description": "Wharton + Yale + ANBIMA Edu + B3 Educação + prateleira completa PF/PJ prontos para atendimento consultivo.",
        },
    ),
    # --- P9: Portfólio Excel Comercial, CV (BR/EN) & Funil Recife (22h | R$ 0) ---
    (
        9,
        "1/3 · 2 Projetos Práticos em Excel para Diferenciar na Entrevista (Gratuito · R$ 0 · 6h)",
        [
            (
                "Construir Planilha #1 — Simulador Líquido Pós-IR (CDB vs LCI/LCA vs Tesouro vs Poupança) com tabela regressiva automática para usar em cases e entrevistas.",
                "Dossiê · Ferramentas Práticas (Gratuito · R$ 0)",
                "https://pedrogouveia001.github.io/roadmap-bancario-elite/#09-cases-praticos-simulacoes",
                3,
            ),
            (
                "Construir Planilha #2 — Dashboard de Carteira ABC & Funil Comercial (NNM, Principalidade, Metas, Conversão e Vencimentos D-30) para provar visão de gestor.",
                "Dossiê · Comercial & CRM (Gratuito · R$ 0)",
                "https://pedrogouveia001.github.io/roadmap-bancario-elite/#07-comercial-relacionamento-elite",
                3,
            ),
        ],
        None,
    ),
    (
        9,
        "2/3 · CV Comercial/Gestão (BR + EN) Sob NDA & 6 Histórias STAR (Gratuito · R$ 0 · 6h)",
        [
            (
                "Montar CV comercial de 1 página destacando Eng. Produção UFPE + CPA/C-Pro R + Forage (BofA/PNC/Citi/JPM) + Michigan/Wharton/Salesforce + Vendas/Gestão sob NDA.",
                "Dossiê · Estratégia de Ingresso (R$ 0)",
                "https://pedrogouveia001.github.io/roadmap-bancario-elite/#08-estrategia-carreira-ingresso-global",
                3,
            ),
            (
                "Treinar 6 histórias STAR em português (e 2 em inglês): meta sob pressão, negociação com stakeholder cético, conflito resolvido, erro corrigido, liderança e ética.",
                "Dossiê · Estratégia de Ingresso (R$ 0)",
                "https://pedrogouveia001.github.io/roadmap-bancario-elite/#08-estrategia-carreira-ingresso-global",
                3,
            ),
        ],
        None,
    ),
    (
        9,
        "3/3 · Funil Recife — Cooperativas & Bancos Privados (Gratuito · R$ 0 · 10h)",
        [
            (
                "Aplicar no Sicredi e Sicoob/Unicred em Recife/RMR (Assistente de Negócios / Agente de Atendimento) + abordar gerentes locais no LinkedIn.",
                "Sicredi & Sicoob Carreiras (Gratuito)",
                "https://www.sicredi.com.br/site/carreiras/",
                5,
            ),
            (
                "Aplicar no Itaú, Bradesco e Santander em Recife (Agente Comercial / Assistente Alta Renda / Uniclass / Select / Prime) mantendo 5–10 abordagens/semana.",
                "Itaú & Bradesco Carreiras (Gratuito)",
                "https://carreiras.itau.com.br/",
                5,
            ),
        ],
        {
            "role": "Ingresso Comercial em Banco / Cooperativa (Recife)",
            "description": "Entrada CLT assinada com portfólio comercial real, certificações ANBIMA e chancelas internacionais no CV.",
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
