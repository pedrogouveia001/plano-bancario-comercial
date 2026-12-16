# -*- coding: utf-8 -*-
"""Gera data/comercial_weeks.json e data/comercial_route.json de forma determinística.

Plano de estudos focado em VENDAS CONSULTIVAS + GESTÃO COMERCIAL/DE PESSOAS para a área bancária (Recife):
- ~66% da carga em Vendas, Atendimento, CRM (HubSpot/Salesforce), Negociação, Gestão Comercial,
  Gestão de Equipes/Liderança e Gestão Financeira PJ
- ~34% nas 2 certificações comerciais obrigatórias (CPA R$ 225 + C-Pro R R$ 500)
- Prioridade absoluta para cursos gratuitos com certificado (R$ 0); pagos opcionais <= R$ 200/mês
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
        "nome": "Consultiva, CRM & C-Pro R",
        "pilares": [3, 4],
        "meta": "Dominar venda consultiva, CRM (HubSpot/Salesforce) e aprovar na C-Pro R (R$ 500)",
    },
    "senior": {
        "nome": "Gestão, Liderança & Negociação",
        "pilares": [5, 6],
        "meta": "Gestão comercial, metas, gestão de equipes/liderança, negociação e roleplay (R$ 0 + LIT opcional)",
    },
    "staff": {
        "nome": "Gestão PJ & Ingresso Recife",
        "pilares": [7, 8],
        "meta": "Gestão financeira/crédito PJ (R$ 0) + CV comercial e funil ativo em cooperativas e bancos de Recife",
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
        "nome": "Atendimento Consultivo, Experiência do Cliente & Vendas (Gratuito · R$ 0)",
        "oque": "Fundação prática de vendas e atendimento com 4 instituições fortes no mercado brasileiro: Sebrae, FGV Online e Fundação Bradesco — 100% gratuito com certificados/declarações.",
        "porque": "Constrói repertório comercial real (escuta ativa, jornada do cliente, funil de vendas, negociação básica) gastando R$ 0 e adicionando marcas reconhecidas no currículo bancário.",
        "sai": [
            "Domínio de atendimento consultivo, gestão de reclamações e fidelização (Sebrae + Bradesco)",
            "Base formal de Administração de Vendas e Experiência do Cliente (FGV)",
            "Certificados gratuitos prontos para LinkedIn e Gupy",
        ],
    },
    3: {
        "nome": "Venda Consultiva B2B, CRM & Prateleira de Mercado (Gratuito · R$ 0)",
        "oque": "Treinamento gratuito nas metodologias e CRMs mais usados no mercado comercial (HubSpot Academy + Salesforce Trailhead) combinado com cursos oficiais da ANBIMA Edu e B3 Educação.",
        "porque": "Bancos privados (Itaú, Bradesco, Santander) e cooperativas operam metas via CRM (especialmente Salesforce) e cobram abordagem consultiva. Saber gerir pipeline e carteira no CRM te diferencia imediatamente.",
        "sai": [
            "Certificados gratuitos de Inbound Sales e Frictionless Sales (HubSpot Academy)",
            "Domínio prático de CRM, gestão de carteira e pipeline (Salesforce Trailhead)",
            "Microcertificações gratuitas de produtos e planejamento (ANBIMA Edu + B3 Educação)",
        ],
    },
    4: {
        "nome": "Certificação C-Pro R (ANBIMA — Relacionamento · Taxa R$ 500)",
        "oque": "Certificação comercial da nova trilha em Y da ANBIMA (45 questões: 30 contextualizadas + 15 cases/árvores de decisão, 2h30). Estudo pelo ANBIMA Edu (R$ 0) + TopInvest Simulados opcional (R$ 39,90/mês).",
        "porque": "É a certificação feita exatamente para quem quer atuar em vendas e gestão de carteira em bancos (Gerente de Relacionamento PF/PJ, Assistente Alta Renda, Cooperativas).",
        "sai": [
            "4 módulos oficiais dominados (prospecção, análise do cliente/API, indicação e monitoramento)",
            "Alta precisão nos 15 cases e árvores de decisão de suitability",
            "Certificado C-Pro R ativo no currículo",
        ],
    },
    5: {
        "nome": "Gestão Comercial, Metas, Equipes & Liderança (Gratuito · R$ 0)",
        "oque": "Núcleo duro de gestão comercial e liderança com cursos gratuitos de Sebrae, HubSpot Academy (Sales Management), ENAP (EV.G) e Fundação Bradesco.",
        "porque": "No banco, você não é apenas um vendedor avulso: você gere uma carteira (metas, indicadores, previsão de receita/forecast, priorização e trabalho em equipe). Esse módulo constrói postura de gestor desde a entrada.",
        "sai": [
            "Gestão de metas, indicadores comerciais, forecast e coaching (Sebrae + HubSpot Sales Management)",
            "Fundamentos de Liderança, Gestão de Equipes e Comunicação Assertiva (ENAP + Sebrae)",
            "Visão de Estratégia de Negócios e Administração (Fundação Bradesco)",
        ],
    },
    6: {
        "nome": "Negociação, Gestão de Carteira & Roleplay (R$ 0 + LIT Opcional <= R$ 129/mês)",
        "oque": "Negociação estruturada (FGV + Santander Open Academy), prática falada de SPIN Selling e objeções de agência + opção paga enxuta de escola de negócios dentro do teto (Saint Paul LIT ~R$ 98–129/mês).",
        "porque": "Consolida toda a teoria de vendas e gestão na hora H: conduzir reuniões difíceis, defender taxa/margem sem dar desconto à toa e passar com folga no roleplay da entrevista.",
        "sai": [
            "Domínio de processo de negociação e comunicação persuasiva (FGV + Santander Open Academy)",
            "4 roleplays comerciais gravados (CDB de concorrente, crédito PJ, seguro/consórcio, marcação a mercado)",
            "Opcional: módulos de gestão e negociação bancária no Saint Paul LIT (<= R$ 129/mês)",
        ],
    },
    7: {
        "nome": "Gestão Financeira & Crédito para Clientes PJ (Gratuito · R$ 0)",
        "oque": "Base gratuita de gestão financeira corporativa e PMEs (FGV Corporate Finance, Sebrae Gestão Financeira e Banco Central) aplicada à venda consultiva de crédito e produtos PJ.",
        "porque": "Em Recife, a porta comercial mais rentável (especialmente em cooperativas como Sicredi/Sicoob e segmentos PJ) exige entender fluxo de caixa, capital de giro e gestão financeira do empresário.",
        "sai": [
            "Leitura prática de fluxo de caixa, capital de giro e estrutura de capital de PMEs (FGV + Sebrae)",
            "Domínio da prateleira real PF/PJ (consignado, giro, consórcio, seguros, previdência, adquirência)",
            "Argumentação consultiva baseada nos números do negócio do cliente",
        ],
    },
    8: {
        "nome": "Reposicionamento & Funil Comercial em Recife (Gratuito · R$ 0)",
        "oque": "CV comercial/gestão de 1 página (respeitando NDA), 6 histórias STAR e funil semanal de candidaturas + abordagem direta a gerentes de Recife (Sicredi, Sicoob, Unicred, Itaú, Bradesco, Santander).",
        "porque": "Seu LinkedIn de Backend Dev não conversa com vagas comerciais. Traduzir sua Eng. de Produção UFPE + cursos de vendas/gestão + CPA/C-Pro R e abordar gestores locais é o que converte em contratação.",
        "sai": [
            "CV focado em vendas, gestão e negócios bancários (100% sob NDA)",
            "6 histórias STAR treinadas para entrevista com RH e gerente geral",
            "Funil ativo rodando em cooperativas e bancos privados de Recife até assinar CLT",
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
    # --- P2: Atendimento, Experiência do Cliente & Vendas (28h | 100% Gratuito R$ 0) ---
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
            "role": "Base Comercial & Atendimento Concluída (R$ 0)",
            "description": "Certificados de Sebrae, FGV e Fundação Bradesco em vendas, atendimento e experiência do cliente sem gastar nada.",
        },
    ),
    # --- P3: Venda Consultiva B2B, CRM & Prateleira de Mercado (26h | 100% Gratuito R$ 0) ---
    (
        3,
        "1/4 · HubSpot Academy — Inbound Sales / Vendas Consultivas (Gratuito · R$ 0 · 6h)",
        [
            (
                "Concluir certificação gratuita 'Inbound Sales' (qualificação, discovery consultivo antes de ofertar, condução de reunião e fechamento).",
                "HubSpot Academy (Gratuito · R$ 0)",
                "https://academy.hubspot.com/courses/inbound-sales",
                6,
            ),
        ],
        None,
    ),
    (
        3,
        "2/4 · HubSpot Academy — Frictionless Sales / Funil & Metas (Gratuito · R$ 0 · 4h)",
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
        "3/4 · Salesforce Trailhead — CRM & Gestão de Carteira de Clientes (Gratuito · R$ 0 · 6h)",
        [
            (
                "Completar trilha gratuita de CRM, Gestão de Contas, Oportunidades e Pipeline no Salesforce Trailhead (CRM usado nos grandes bancos) + badges.",
                "Salesforce Trailhead (Gratuito · R$ 0)",
                "https://trailhead.salesforce.com/",
                6,
            ),
        ],
        None,
    ),
    (
        3,
        "4/4 · ANBIMA Edu & B3 Educação — Produtos & Planejamento (Gratuito · R$ 0 · 10h)",
        [
            (
                "Concluir 'Planejamento de Investimentos' e 'Mercado Financeiro de A a Z' no ANBIMA Edu + emitir microcertificações gratuitas.",
                "ANBIMA Edu (Gratuito · R$ 0)",
                "https://anbimaedu.com.br/",
                5,
            ),
            (
                "Concluir 'Carreira no Mercado Financeiro' e módulos de Renda Fixa / Fundos no Hub B3 Educação + certificado B3.",
                "B3 Educação (Gratuito · R$ 0)",
                "https://edu.b3.com.br/",
                5,
            ),
        ],
        {
            "role": "Domínio de Venda Consultiva & CRM Bancário (R$ 0)",
            "description": "Certificados HubSpot + badges Salesforce CRM + ANBIMA Edu + B3 Educação prontos para provar execução comercial estruturada.",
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
            "description": "Habilitação comercial completa para Gerente de Relacionamento PF/PJ, Assistente Alta Renda e Cooperativas.",
        },
    ),
    # --- P5: Gestão Comercial, Metas, Equipes & Liderança (30h | 100% Gratuito R$ 0) ---
    (
        5,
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
        5,
        "2/4 · HubSpot Academy — Sales Management Training (Gratuito · R$ 0 · 6h)",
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
        5,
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
        5,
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
    # --- P6: Negociação, Gestão de Carteira & Roleplay (24h | R$ 0 + LIT Opcional <= R$ 129/mês) ---
    (
        6,
        "1/3 · FGV Online & Santander Open Academy — Negociação e Processos (Gratuito · R$ 0 · 8h)",
        [
            (
                "Concluir na FGV Online: 'Aspectos Conceituais Associados ao Processo de Negociação' + 'Fundamentos de Gestão por Processos'.",
                "FGV Online (Gratuito · R$ 0)",
                "https://educacao-executiva.fgv.br/cursos/gratuitos",
                4,
            ),
            (
                "Concluir módulos curtos de Negociação, Liderança e Comunicação Persuasiva no Santander Open Academy + certificados.",
                "Santander Open Academy (Gratuito · R$ 0)",
                "https://www.santanderopenacademy.com/pt_br/index.html",
                4,
            ),
        ],
        None,
    ),
    (
        6,
        "2/3 · SPIN Selling, Gestão de Carteira ABC & 4 Roleplays Gravados (Gratuito · R$ 0 · 8h)",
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
        None,
    ),
    (
        6,
        "3/3 · [OPCIONAL <= R$ 129/mês] Saint Paul LIT — Negociação & Gestão Comercial Financeira",
        [
            (
                "Opcional (só assinar se couber no orçamento): cursar pílulas de Negociação, Vendas Consultivas e Gestão Comercial no LIT Onlearning (Saint Paul — planos promo ~R$ 98–129/mês). Se quiser custo zero, pular direto para o P7.",
                "Saint Paul LIT (Opcional · ~R$ 98–129/mês)",
                "https://www.lit.com.br/",
                8,
            ),
        ],
        None,
    ),
    # --- P7: Gestão Financeira & Crédito para Clientes PJ (16h | 100% Gratuito R$ 0) ---
    (
        7,
        "1/3 · FGV Online — Corporate Finance & Matemática Financeira (Gratuito · R$ 0 · 6h)",
        [
            (
                "Concluir 'Fundamentos Aplicados a Corporate Finance' e módulo de matemática financeira / planejamento na FGV Online (base para atender empresários PJ).",
                "FGV Online (Gratuito · R$ 0)",
                "https://educacao-executiva.fgv.br/cursos/gratuitos",
                6,
            ),
        ],
        None,
    ),
    (
        7,
        "2/3 · Sebrae & Banco Central — Gestão Financeira de PMEs e Crédito (Gratuito · R$ 0 · 6h)",
        [
            (
                "Concluir curso gratuito de Gestão Financeira / Fluxo de Caixa no Sebrae (entender a dor real de capital de giro do pequeno/médio empresário).",
                "Sebrae (Gratuito · R$ 0)",
                "https://sebrae.com.br/sites/PortalSebrae/cursosonline",
                3,
            ),
            (
                "Concluir módulos de Cidadania Financeira, finanças comportamentais e crédito consciente no portal do Banco Central.",
                "Banco Central do Brasil (Gratuito · R$ 0)",
                "https://www.bcb.gov.br/cidadaniafinanceira",
                3,
            ),
        ],
        None,
    ),
    (
        7,
        "3/3 · Prateleira Bancária PF/PJ na Prática (Gratuito · R$ 0 · 4h)",
        [
            (
                "Montar guia de bolso de 1 página com pitch consultivo de 2 frases para cada produto: crédito consignado, capital de giro, financiamento, consórcio, seguro vida/prestamista, PGBL/VGBL e maquininha.",
                "Dossiê · Produtos PF/PJ (Gratuito · R$ 0)",
                "https://pedrogouveia001.github.io/roadmap-bancario-elite/#04-dominio-tecnico-produtos",
                4,
            ),
        ],
        {
            "role": "Domínio de Gestão Financeira & Prateleira PJ (R$ 0)",
            "description": "Pronto para conversar de negócio, caixa e crédito com clientes PF e empresários PJ em entrevistas e agências.",
        },
    ),
    # --- P8: Reposicionamento & Funil Comercial em Recife (18h | R$ 0) ---
    (
        8,
        "1/3 · CV Comercial/Gestão & LinkedIn Reposicionado Sob NDA (Gratuito · R$ 0 · 8h)",
        [
            (
                "Montar CV comercial de 1 página destacando Eng. Produção UFPE + CPA/C-Pro R + trilha de Vendas/Gestão/CRM + experiência analítica sob NDA.",
                "Dossiê · Estratégia de Ingresso (R$ 0)",
                "https://pedrogouveia001.github.io/roadmap-bancario-elite/#08-estrategia-carreira-ingresso-global",
                4,
            ),
            (
                "Preparar 6 histórias no método STAR (meta difícil, negociação com stakeholder cético, gestão de conflito, erro corrigido, liderança, ética).",
                "Dossiê · Estratégia de Ingresso (R$ 0)",
                "https://pedrogouveia001.github.io/roadmap-bancario-elite/#08-estrategia-carreira-ingresso-global",
                4,
            ),
        ],
        None,
    ),
    (
        8,
        "2/3 · Funil Recife — Cooperativas de Crédito (Sicredi, Sicoob, Unicred)",
        [
            (
                "Aplicar para Assistente de Negócios / Agente de Atendimento em Recife/RMR no portal do Sicredi e abordar gerentes locais no LinkedIn.",
                "Sicredi Carreiras (Gratuito)",
                "https://www.sicredi.com.br/site/carreiras/",
                3,
            ),
            (
                "Aplicar no portal do Sicoob e cooperativas atuantes em Pernambuco destacando perfil de vendas consultivas, gestão PJ e CPA/C-Pro R.",
                "Sicoob Carreiras (Gratuito)",
                "https://www.sicoob.com.br/web/sicoob/trabalhe-conosco",
                3,
            ),
        ],
        None,
    ),
    (
        8,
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
            "description": "Entrada CLT assinada (Assistente de Negócios, Agente Comercial ou Gerente Jr.) com foco em vendas e gestão de carteira.",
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
