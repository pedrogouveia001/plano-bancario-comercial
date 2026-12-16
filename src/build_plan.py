# -*- coding: utf-8 -*-
"""Gera data/comercial_weeks.json e data/comercial_route.json de forma determinística.

Plano de estudos focado na Área Comercial Bancária (Recife / Brasil):
- Certificações ANBIMA 2026 (CPA -> C-Pro R -> C-Pro I) + Planejar (CFP®) + CFA® Level I
- Cursos gratuitos e pagos de atendimento, vendas consultivas e negociação que dialogam com bancos
- Funil prático de ingresso em cooperativas e bancos privados em Recife
"""
from __future__ import annotations

import json
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"

LEVELS = {
    "base": {
        "nome": "Entrada Comercial",
        "pilares": [1, 2, 3],
        "meta": "Aprovar na CPA ANBIMA 2026 + concluir cursos gratuitos e pagos de vendas bancárias (FEBRABAN / ABBC)",
    },
    "pleno": {
        "nome": "Alta Renda & Ingresso",
        "pilares": [4, 5, 6],
        "meta": "Aprovar na C-Pro R, dominar venda consultiva (SPIN + roleplay) e assinar entrada CLT em Recife",
    },
    "senior": {
        "nome": "Especialista & CFP®",
        "pilares": [7, 8, 9],
        "meta": "Aprovar na C-Pro I, elevar negociação B2B/executivo (Insper/Saint Paul) e concluir CFP® (8 módulos)",
    },
    "staff": {
        "nome": "Private & Elite Global",
        "pilares": [10],
        "meta": "Valuation para atendimento a empresários (Damodaran) e preparação estruturada CFA® Level I",
    },
}

INTROS = {
    1: {
        "nome": "Certificação CPA (ANBIMA 2026)",
        "oque": "Certificação de entrada obrigatória do novo modelo ANBIMA 2026 (50 questões: 40 contextualizadas + 10 árvores de decisão, 2h30, corte 70%, taxa R$ 225). Pré-requisito formal para C-Pro R e C-Pro I.",
        "porque": "Sem CPA ativa, 90% das vagas comerciais em bancos privados e cooperativas em Recife cortam o currículo já na triagem automática. Como você já bateu 45/50 (90%) no Simulado #1, o foco aqui é fechar os 5 erros e aprovar rápido.",
        "sai": [
            "Erros do Simulado #1 corrigidos sem hesitação (FIIs, PGBL/VGBL, finanças comportamentais, ética)",
            "3 simulados balanceados >= 85% em tempo de prova",
            "Certificado CPA ANBIMA ativo no currículo e LinkedIn",
        ],
    },
    2: {
        "nome": "Vendas & Atendimento — Base Gratuita",
        "oque": "Trilha enxuta de cursos gratuitos com certificado de instituições reconhecidas pelo RH bancário e PMEs: Sebrae, Fundação Bradesco (Escola Virtual), FGV Online e Santander Open Academy.",
        "porque": "Quem vem de Engenharia/TI precisa comprovar interesse real em atendimento e negociação sem gastar semanas nem dinheiro à toa. Sebrae conversa direto com conta PJ e cooperativas (Sicredi/Sicoob/Unicred); Bradesco e FGV reforçam marca no CV.",
        "sai": [
            "Vocabulário comercial de atendimento consultivo e gestão de objeções",
            "Certificados gratuitos de Sebrae, Fundação Bradesco, FGV e Santander Open Academy",
            "Base de relacionamento voltada a varejo PF, PMEs e cooperativas",
        ],
    },
    3: {
        "nome": "Vendas Bancárias — Chancela FEBRABAN & ABBC (Pagos)",
        "oque": "Cursos pagos de curta duração emitidos diretamente pelas duas maiores associações de bancos do Brasil: FEBRABAN Educação (antigo INFI) e ABBC.",
        "porque": "Cursos genéricos de 'gurus de vendas' não dialogam com compliance, suitability e margem bancária. FEBRABAN e ABBC falam exatamente a língua dos gerentes regionais de Itaú, Bradesco, Santander, Safra e cooperativas.",
        "sai": [
            "Domínio de abordagem consultiva, ciclo de vida e objeções em produtos bancários",
            "Visão integrada da prateleira PF/PJ (crédito, seguros, consórcio, previdência, adquirência)",
            "Negociação focada em LTV, cross-sell e defesa de margem para clientes PJ/Alta Renda",
        ],
    },
    4: {
        "nome": "Certificação C-Pro R (ANBIMA — Relacionamento)",
        "oque": "Certificação comercial da nova trilha em Y da ANBIMA (45 questões: 30 contextualizadas + 15 cases/árvores de decisão, 2h30, taxa R$ 500). Exige CPA ativa.",
        "porque": "É a credencial que separa o atendimento básico de agência das cadeiras comerciais de maior remuneração: Assistente Alta Renda, Gerente de Relacionamento PF/PJ (Uniclass, Select, Prime, Safra) e Cooperativas.",
        "sai": [
            "Domínio dos 4 módulos oficiais (prospecção, análise do cliente, indicação e monitoramento)",
            "Alta precisão em cases e árvores de decisão de suitability (API)",
            "Certificado C-Pro R ativo no currículo",
        ],
    },
    5: {
        "nome": "Venda Consultiva, Prateleira PF/PJ & Roleplay",
        "oque": "Aplicação prática de SPIN Selling, método de reunião consultiva em 4 fases, produtos reais de agência (crédito, consórcio, seguros, PGBL/VGBL, matriz pós-IR) e simulações faladas de objeções.",
        "porque": "A maioria dos engenheiros é reprovada na entrevista comercial não por falta de inteligência, mas por empurrar produto sem fazer discovery ou travar no roleplay ('me venda este produto').",
        "sai": [
            "Execução fluida de reunião consultiva (Discovery -> Diagnóstico -> 3 Caixas -> Fechamento)",
            "Respostas prontas para as 5 objeções clássicas de agência e CDB de concorrente",
            "Explicação clara e em 2 frases de cada produto da prateleira PF/PJ",
        ],
    },
    6: {
        "nome": "Funil Comercial Recife (CV, Cooperativas & Bancos)",
        "oque": "Reposicionamento completo de CV e LinkedIn (respeitando NDA), preparação de 6 histórias STAR e funil ativo de candidaturas + abordagem direta a gerentes de Recife (Sicredi, Sicoob, Unicred, Itaú, Bradesco, Santander).",
        "porque": "Seu LinkedIn atual de Backend Dev gera rejeição automática em vagas comerciais. Em Recife, cooperativas e bancos privados contratam muito via indicação de gerentes de agência combinada com Gupy/portais oficiais.",
        "sai": [
            "CV comercial bancário de 1 página sem ruído técnico e sob compliance de NDA",
            "Cadência semanal de candidaturas e abordagens diretas a gestores de Recife",
            "Prontidão completa para entrevista STAR + dinâmica comercial",
        ],
    },
    7: {
        "nome": "Certificação C-Pro I (ANBIMA — Investimentos)",
        "oque": "Perna técnica avançada da trilha em Y da ANBIMA (40 questões, 2h30, exige CPA ativa), voltada a construção de carteiras, produtos complexos e suporte técnico a gerentes.",
        "porque": "Libera a transição de gerente/assistente comercial para Especialista de Investimentos, elevando remuneração fixa, variável e autoridade técnica frente a clientes Alta Renda.",
        "sai": [
            "Domínio técnico de RF, RV, fundos, derivativos, previdência e tributação",
            "Capacidade de estruturar carteiras recomendadas e monitorar risco/retorno",
            "Certificado C-Pro I ativo",
        ],
    },
    8: {
        "nome": "Negociação Executiva & Vendas B2B Tier 1 (Pagos)",
        "oque": "Formação executiva paga em escolas de negócios referência no mercado financeiro: Insper (Negociação Estratégica — Modelo Harvard / Vendas B2B) e Saint Paul / LIT.",
        "porque": "Recomendado após o ingresso no banco (idealmente com subsídio corporativo) para subir o nível de negociação com empresários, médicos, CFOs e clientes PJ/Alta Renda.",
        "sai": [
            "Negociação baseada em princípios (Método Harvard) em mesas complexas",
            "Storytelling de valor e condução de vendas consultivas B2B/PJ",
            "Sinalização executiva Tier 1 no currículo",
        ],
    },
    9: {
        "nome": "Certificação CFP® (Planejar — 8 Módulos)",
        "oque": "Certificação internacional de Planejamento Financeiro Pessoal (140 questões / 7h em prova completa ou modular + Plano Financeiro Integrado + comprovação de experiência PF).",
        "porque": "É o padrão ouro do Brasil para Especialista Sênior e porta de entrada real para Private Banking. Buscar subsídio/bolsa do banco após o ingresso.",
        "sai": [
            "Domínio dos 8 módulos (planejamento, investimentos, aposentadoria, riscos/seguros, fiscal, sucessório, ética)",
            "Plano Financeiro Integrado aprovado",
            "Elegibilidade ao selo CFP®",
        ],
    },
    10: {
        "nome": "Valuation para Empresários & CFA® Level I",
        "oque": "Aulas abertas de Valuation & Corporate Finance (Aswath Damodaran — NYU Stern, gratuito) + preparação estruturada para o CFA® Level I (com patrocínio do banco).",
        "porque": "Alavanca sua graduação em Engenharia de Produção para conversar de igual para igual com donos de empresas sobre WACC, dívida, caixa e M&A — e abre a trilha Private Global / Asset / Corporate.",
        "sai": [
            "Leitura crítica de balanços, WACC, fluxo de caixa e estrutura de capital PJ",
            "Base consolidada para o exame CFA® Level I (e futura equivalência CFG/CGA)",
            "Posicionamento híbrido comercial + quantitativo de elite",
        ],
    },
}

# Cada bloco vira semanas de até 8h sem misturar módulos.
# Estrutura: (fase_num, course_title, [(text, platform, link, hours), ...], optional_milestone_dict)
MODULES_PLAN = [
    # --- P1: CPA ANBIMA 2026 (26h) ---
    (
        1,
        "1/3 · CPA ANBIMA 2026 — Correção dos 5 Erros do Simulado #1",
        [
            (
                "Corrigir Q24 e Q29: tributação de FIIs (20% DARF no ganho de capital, sem isenção de R$ 20k) e PGBL (IR sobre total) vs VGBL (IR sobre rendimentos).",
                "ANBIMA Edu (Gratuito)",
                "https://anbimaedu.com.br/",
                4,
            ),
            (
                "Corrigir Q33, Q34 e Q35: finanças comportamentais (Aversão à Perda / Efeito Disposição vs Ancoragem) e práticas vedadas (Churning vs Spoofing).",
                "ANBIMA Edu (Gratuito)",
                "https://anbimaedu.com.br/",
                4,
            ),
        ],
        None,
    ),
    (
        1,
        "2/3 · CPA ANBIMA 2026 — Simulados Balanceados & Árvores de Decisão",
        [
            (
                "Executar Simulado Balanceado #1 (50 questões em 2h30, foco nas 10 questões de árvore de decisão) e revisar 100% dos erros.",
                "TopInvest · Simulados",
                "https://www.topinvest.com.br/",
                5,
            ),
            (
                "Executar Simulado Balanceado #2 (50 questões cronometradas) buscando >= 85% de acertos gerais e >= 80% em contextualizadas.",
                "TopInvest · Simulados",
                "https://www.topinvest.com.br/",
                5,
            ),
            (
                "Executar Simulado Balanceado #3 de validação final + revisão de ética, PLD/FT, API (suitability) e produtos básicos.",
                "ANBIMA Certificações",
                "https://www.anbima.com.br/pt_br/educar/certificacoes/",
                4,
            ),
        ],
        None,
    ),
    (
        1,
        "3/3 · CPA ANBIMA 2026 — Inscrição e Prova Oficial (Taxa R$ 225)",
        [
            (
                "Agendar e realizar exame oficial da Nova CPA (50 questões, 2h30, nota de corte 70% = 35 acertos) e emitir certificado no ANBIMA Edu.",
                "ANBIMA Edu · Exame Oficial (Pago R$ 225)",
                "https://anbimaedu.com.br/",
                4,
            ),
        ],
        {
            "role": "Certificado CPA ANBIMA 2026",
            "description": "Pré-requisito obrigatório destravado: currículo habilitado para triagem comercial em bancos privados e cooperativas.",
        },
    ),
    # --- P2: Vendas & Atendimento — Base Gratuita (26h) ---
    (
        2,
        "1/4 · Sebrae — Atendimento ao Cliente (Gratuito · 8h · Certificado)",
        [
            (
                "Concluir módulos 1 e 2: princípios de atendimento consultivo, geração de valor, escuta ativa e jornada do cliente.",
                "Sebrae (Gratuito)",
                "https://sebrae.com.br/sites/PortalSebrae/cursosonline",
                4,
            ),
            (
                "Concluir módulos finais: gestão de reclamações, fidelização, uso de CRM e emissão do certificado digital Sebrae.",
                "Sebrae (Gratuito)",
                "https://sebrae.com.br/sites/PortalSebrae/cursosonline",
                4,
            ),
        ],
        None,
    ),
    (
        2,
        "2/4 · Sebrae — Negociação & Comunicação no Processo de Vendas (Gratuito · 7h)",
        [
            (
                "Concluir 'Comunicação no Processo de Vendas para Pequenos Negócios' (abordagem empática, ciclo comercial e perfil de PMEs/conta PJ).",
                "Sebrae (Gratuito)",
                "https://sebrae.com.br/sites/PortalSebrae/cursosonline",
                4,
            ),
            (
                "Concluir 'Negociação para Empreendedores' (acordos ganha-ganha, condução de objeções e fechamento) e emitir certificado.",
                "Sebrae (Gratuito)",
                "https://sebrae.com.br/sites/PortalSebrae/cursosonline",
                3,
            ),
        ],
        None,
    ),
    (
        2,
        "3/4 · Fundação Bradesco — Atendimento ao Público & Comunicação (Gratuito · 6h)",
        [
            (
                "Concluir curso de Atendimento ao Público / Postura Profissional na Escola Virtual Fundação Bradesco + avaliação final.",
                "Fundação Bradesco (Gratuito)",
                "https://www.ev.org.br/cursos",
                3,
            ),
            (
                "Concluir curso de Comunicação Empresarial ou Estratégia de Negócios na Escola Virtual Fundação Bradesco + certificado.",
                "Fundação Bradesco (Gratuito)",
                "https://www.ev.org.br/cursos",
                3,
            ),
        ],
        None,
    ),
    (
        2,
        "4/4 · FGV Online & Santander Open Academy — Negociação (Gratuito · 5h)",
        [
            (
                "Concluir curso gratuito FGV: 'Aspectos Conceituais Associados ao Processo de Negociação' ou 'Empreendedorismo para o Mercado Financeiro'.",
                "FGV Online (Gratuito)",
                "https://educacao-executiva.fgv.br/cursos/gratuitos",
                3,
            ),
            (
                "Concluir 1 módulo curto de Negociação ou Comunicação Persuasiva no Santander Open Academy + certificado.",
                "Santander Open Academy (Gratuito)",
                "https://www.santanderopenacademy.com/pt_br/index.html",
                2,
            ),
        ],
        {
            "role": "Base Comercial Gratuita Concluída",
            "description": "Certificados Sebrae, Fundação Bradesco, FGV e Santander emitidos sem atrasar as certificações ANBIMA.",
        },
    ),
    # --- P3: Cursos Pagos de Chancela Bancária FEBRABAN & ABBC (34h) ---
    (
        3,
        "1/3 · FEBRABAN Educação — Estratégias de Atendimento e Vendas em Produtos Bancários (Pago · ~18h)",
        [
            (
                "Consultar turma vigente e concluir bloco 1: comportamento do consumidor bancário, ciclo de vida e jornada multicanal do cliente.",
                "FEBRABAN Educação (Pago)",
                "https://febrabaneducacao.com.br/cursos",
                6,
            ),
            (
                "Concluir bloco 2: técnicas de abordagem consultiva, rapport, conexão e apresentação de valor em produtos financeiros.",
                "FEBRABAN Educação (Pago)",
                "https://febrabaneducacao.com.br/cursos",
                6,
            ),
            (
                "Concluir bloco 3: gestão prática de objeções em agência, pós-venda, fidelização e emissão do certificado oficial FEBRABAN.",
                "FEBRABAN Educação (Pago)",
                "https://febrabaneducacao.com.br/cursos",
                6,
            ),
        ],
        None,
    ),
    (
        3,
        "2/3 · FEBRABAN Educação — Introdução aos Principais Produtos e Serviços Bancários EAD (Pago · ~8h)",
        [
            (
                "Estudar prateleira PF e PJ (conta, crédito consignado, capital de giro, financiamentos, cartões, adquirência, seguros e consórcios).",
                "FEBRABAN Educação (Pago)",
                "https://febrabaneducacao.com.br/cursos",
                4,
            ),
            (
                "Estudar custos, tributação, oferta responsável (autorregulação FEBRABAN/BCB) e emitir certificado.",
                "FEBRABAN Educação (Pago)",
                "https://febrabaneducacao.com.br/cursos",
                4,
            ),
        ],
        None,
    ),
    (
        3,
        "3/3 · ABBC — Negociação e Vendas Consultivas para o Mercado Financeiro (Pago · ~8h)",
        [
            (
                "Concluir módulo 1: migração de venda transacional para consultiva/corporativa, LTV e proteção de margem em negociações bancárias.",
                "ABBC Educação Executiva (Pago)",
                "https://abbc.org.br/educacao-executiva/",
                4,
            ),
            (
                "Concluir módulo 2: cross-sell/up-sell estruturado, defesa de propostas para empresários/CFOs, gestão de carteira e certificado ABBC.",
                "ABBC Educação Executiva (Pago)",
                "https://abbc.org.br/educacao-executiva/",
                4,
            ),
        ],
        {
            "role": "Chancela Bancária Comercial (FEBRABAN + ABBC)",
            "description": "Formação comercial paga diretamente das federações bancárias — forte diferenciação para Itaú, Bradesco, Santander, Safra e Cooperativas.",
        },
    ),
    # --- P4: Certificação C-Pro R ANBIMA (48h) ---
    (
        4,
        "1/4 · C-Pro R — Módulo 1: Prospecção e Relacionamento com o Investidor",
        [
            (
                "Estudar prospecção ética, construção de confiança, jornada de relacionamento e comunicação transparente no modelo ANBIMA 2026.",
                "ANBIMA Edu (Gratuito / Oficial)",
                "https://anbimaedu.com.br/",
                6,
            ),
            (
                "Resolver bateria de questões contextualizadas do Módulo 1 + revisão dos erros.",
                "TopInvest · Preparatório C-Pro R",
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
                "ANBIMA Edu (Gratuito / Oficial)",
                "https://anbimaedu.com.br/",
                6,
            ),
            (
                "Resolver bateria de questões de análise de perfil e desenquadramento (API vencido, recusa de perfil, termo de ciência).",
                "TopInvest · Preparatório C-Pro R",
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
                "Dominar indicação de renda fixa, renda variável, fundos (Resolução CVM 175), previdência (PGBL/VGBL), COE e tributação comparada.",
                "ANBIMA Edu (Gratuito / Oficial)",
                "https://anbimaedu.com.br/",
                8,
            ),
            (
                "Resolver bateria de cases de indicação de produtos para perfis conservador, moderado e arrojado.",
                "TopInvest · Preparatório C-Pro R",
                "https://www.topinvest.com.br/",
                6,
            ),
        ],
        None,
    ),
    (
        4,
        "4/4 · C-Pro R — Módulo 4, Simulados de Árvore de Decisão & Prova Oficial (Taxa R$ 500)",
        [
            (
                "Estudar Módulo 4 (análise de portfólio, rebalanceamento e monitoramento contínuo) + 2 simulados completos (45q em 2h30: 30 contextualizadas + 15 cases/árvores).",
                "ANBIMA Certificações",
                "https://www.anbima.com.br/pt_br/educar/certificacoes/",
                8,
            ),
            (
                "Agendar e aprovar na prova oficial C-Pro R (taxa R$ 500) e atualizar selo no LinkedIn e CV.",
                "ANBIMA Edu · Exame Oficial (Pago R$ 500)",
                "https://anbimaedu.com.br/",
                4,
            ),
        ],
        {
            "role": "Certificado C-Pro R ANBIMA",
            "description": "Habilitação comercial completa para Varejo Alta Renda (Uniclass/Select/Prime), Gerência PJ e Cooperativas.",
        },
    ),
    # --- P5: Venda Consultiva, Prateleira PF/PJ & Roleplay (24h) ---
    (
        5,
        "1/2 · Prateleira Bancária Real & Cidadania Financeira (BCB + Dossiê)",
        [
            (
                "Estudar módulos de Cidadania Financeira, finanças comportamentais e crédito consciente no portal do Banco Central.",
                "Banco Central do Brasil (Gratuito)",
                "https://www.bcb.gov.br/cidadaniafinanceira",
                4,
            ),
            (
                "Mapear em ficha de 1 página a prateleira PF/PJ (crédito consignado, capital de giro, consórcio, seguro de vida/prestamista, previdência, adquirência e matriz pós-IR).",
                "Dossiê · Módulo 04 Produtos",
                "https://pedrogouveia001.github.io/roadmap-bancario-elite/#04-dominio-tecnico-produtos",
                6,
            ),
        ],
        None,
    ),
    (
        5,
        "2/2 · SPIN Selling, Reunião Consultiva em 4 Fases & Roleplay de Objeções",
        [
            (
                "Estudar e roteirizar o método de reunião consultiva em 4 fases (Discovery SPIN -> Diagnóstico -> 3 Caixas -> Fechamento) e as 5 objeções clássicas de agência.",
                "Dossiê · Módulo 07 Comercial",
                "https://pedrogouveia001.github.io/roadmap-bancario-elite/#07-comercial-relacionamento-elite",
                6,
            ),
            (
                "Executar e gravar 4 simulações de roleplay (10 min cada): cliente conservador com CDB de banco digital, empresário PJ com crédito caro, objeção de seguro/consórcio e marcação a mercado.",
                "Dossiê · Módulo 09 Cases",
                "https://pedrogouveia001.github.io/roadmap-bancario-elite/#09-cases-praticos-simulacoes",
                8,
            ),
        ],
        None,
    ),
    # --- P6: Funil de Contratação em Recife (18h) ---
    (
        6,
        "1/3 · Reposicionamento de CV Comercial & LinkedIn (Sob NDA)",
        [
            (
                "Montar CV comercial bancário de 1 página (Eng. Produção UFPE + CPA/C-Pro R + FEBRABAN/ABBC + portfólio/decisão no CDSID, respeitando NDA).",
                "Dossiê · Módulo 08 Ingresso",
                "https://pedrogouveia001.github.io/roadmap-bancario-elite/#08-estrategia-carreira-ingresso-global",
                4,
            ),
            (
                "Preparar 6 histórias no método STAR (meta sob pressão, stakeholder cético convencido com dados, erro corrigido, ética, aprendizado rápido, priorização).",
                "Dossiê · Módulo 08 Ingresso",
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
                "Aplicar para vagas de Assistente de Negócios / Agente de Atendimento em Recife/RMR no portal do Sicredi e abordar gerentes locais no LinkedIn.",
                "Sicredi Carreiras",
                "https://www.sicredi.com.br/site/carreiras/",
                3,
            ),
            (
                "Aplicar no portal do Sicoob e cadastrar perfil em cooperativas atuantes em Pernambuco (Sicoob/Unicred) destacando perfil consultivo + CPA/C-Pro R.",
                "Sicoob Carreiras",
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
                "Aplicar no portal de carreiras do Itaú (Agente Comercial / Assistente Alta Renda / Uniclass / Personnalité) e abordar gerentes de agência de Recife.",
                "Itaú Carreiras",
                "https://carreiras.itau.com.br/",
                2,
            ),
            (
                "Aplicar nos portais de Bradesco e Santander (Assistente Comercial / Select / Prime / Novos Talentos) mantendo cadência de 5–10 abordagens/semana.",
                "Bradesco Carreiras",
                "https://banco.bradesco/html/classic/sobre/trabalhe-conosco/index.shtm",
                2,
            ),
        ],
        {
            "role": "Ingresso Comercial em Banco / Cooperativa (Recife)",
            "description": "Entrada assinada em regime CLT (Assistente de Negócios, Agente Comercial ou Gerente/Especialista Jr.) para iniciar track record de carteira.",
        },
    ),
    # --- P7: Certificação C-Pro I ANBIMA (54h) ---
    (
        7,
        "1/3 · C-Pro I — Produtos Complexos, Fundos & Derivativos",
        [
            (
                "Estudar renda fixa avançada (marcação a mercado, duration, crédito privado), fundos estruturados (FIDC, FIP, FII, CVM 175) e derivativos (hedge e alavancagem).",
                "ANBIMA Edu (Oficial)",
                "https://anbimaedu.com.br/",
                16,
            ),
        ],
        None,
    ),
    (
        7,
        "2/3 · C-Pro I — Construção de Carteiras, Risco & Tributação Avançada",
        [
            (
                "Dominar alocação estratégica/tática, medidas de risco/retorno (Sharpe, Treynor, Beta, VaR), tributação onshore/offshore (Lei 14.754) e previdência avançada.",
                "TopInvest · Preparatório C-Pro I",
                "https://www.topinvest.com.br/",
                16,
            ),
        ],
        None,
    ),
    (
        7,
        "3/3 · C-Pro I — Simulados Cronometrados & Prova Oficial",
        [
            (
                "Executar 4 simulados completos (40 questões em 2h30) com foco técnico >= 85% e revisar pontos de cálculo financeiro (HP-12C).",
                "ANBIMA Certificações",
                "https://www.anbima.com.br/pt_br/educar/certificacoes/",
                16,
            ),
            (
                "Agendar e aprovar na prova oficial C-Pro I para habilitar atuação como Especialista de Investimentos.",
                "ANBIMA Edu · Exame Oficial (Pago)",
                "https://anbimaedu.com.br/",
                6,
            ),
        ],
        {
            "role": "Certificado C-Pro I ANBIMA",
            "description": "Qualificação técnica avançada concluída: elegível a Especialista de Investimentos e suporte a carteiras de maior ticket.",
        },
    ),
    # --- P8: Negociação Executiva & Vendas B2B Tier 1 (30h) ---
    (
        8,
        "1/2 · Insper — Negociação Estratégica (Modelo Harvard) / Vendas B2B (Pago · Subsídio)",
        [
            (
                "Solicitar subsídio corporativo (após ingresso no banco) e concluir módulo de planejamento de negociação complexa e Método Harvard.",
                "Insper Educação Executiva (Pago)",
                "https://www.insper.edu.br/pt/cursos/educacao-executiva",
                8,
            ),
            (
                "Concluir módulo prático de vendas B2B de alto desempenho, gestão de conflitos e storytelling de valor para empresários/PJ.",
                "Insper Educação Executiva (Pago)",
                "https://www.insper.edu.br/pt/cursos/educacao-executiva",
                8,
            ),
        ],
        None,
    ),
    (
        8,
        "2/2 · Saint Paul / LIT — Negociação & Relacionamento no Mercado Financeiro (Pago)",
        [
            (
                "Concluir trilha de Técnicas de Negociação e Vendas Consultivas aplicadas ao ecossistema de bancos, assets e corretoras.",
                "Saint Paul Escola de Negócios (Pago)",
                "https://www.saintpaul.com.br/",
                8,
            ),
            (
                "Aplicar pílulas práticas da plataforma LIT Onlearning em simulações de reuniões com clientes Alta Renda e PJ.",
                "LIT · Saint Paul (Pago)",
                "https://www.lit.com.br/",
                6,
            ),
        ],
        None,
    ),
    # --- P9: Certificação CFP® Planejar (140h) ---
    (
        9,
        "1/3 · CFP® Bloco 1 — Planejamento, Gestão Financeira, Investimentos, Aposentadoria e Ética",
        [
            (
                "Estudar Módulos 1, 2 e 8 (Processo de Planejamento Financeiro, Gestão Financeira/Fluxo de Caixa e Ética/Regulação Planejar).",
                "Planejar · CFP® (Buscar Bolsa Banco)",
                "https://www.planejar.org.br/",
                24,
            ),
            (
                "Estudar Módulos 3 e 4 (Gestão de Investimentos e Planejamento da Aposentadoria — aproveitando base de C-Pro I).",
                "Planejar · CFP®",
                "https://www.planejar.org.br/",
                32,
            ),
        ],
        None,
    ),
    (
        9,
        "2/3 · CFP® Bloco 2 — Riscos/Seguros, Planejamento Fiscal e Sucessório",
        [
            (
                "Estudar Módulo 5 (Gestão de Riscos e Seguros: vida, patrimonial, sucessório e proteção de sócios).",
                "Planejar · CFP®",
                "https://www.planejar.org.br/",
                20,
            ),
            (
                "Estudar Módulos 6 e 7 (Planejamento Fiscal PF/PJ e Planejamento Sucessório: ITCMD, holdings, doação, testamento e previdência).",
                "Planejar · CFP®",
                "https://www.planejar.org.br/",
                32,
            ),
        ],
        None,
    ),
    (
        9,
        "3/3 · CFP® — Simulados (140q / 7h), Plano Integrado & Prova Oficial",
        [
            (
                "Rodar simulados completos de 140 questões (7h) com foco em casos integrados multidisciplinares e gestão de tempo.",
                "Planejar · CFP®",
                "https://www.planejar.org.br/",
                24,
            ),
            (
                "Realizar prova oficial CFP®, entregar o Plano Financeiro Integrado e protocolar comprovação de experiência PF.",
                "Planejar · Exame Oficial CFP® (Pago)",
                "https://www.planejar.org.br/",
                8,
            ),
        ],
        {
            "role": "Planejador Financeiro CFP® (Planejar)",
            "description": "Padrão ouro do planejamento patrimonial no Brasil: habilita Especialista Sênior e acesso ao Private Banking.",
        },
    ),
    # --- P10: Valuation para Empresários & CFA® Level I (90h) ---
    (
        10,
        "1/2 · Aswath Damodaran (NYU Stern Aberto) — Valuation & Corporate Finance (Gratuito · 30h)",
        [
            (
                "Estudar Corporate Finance (custo de capital, WACC, estrutura de dívida e política de dividendos) para atender empresários e sócios PJ.",
                "NYU Stern · Damodaran (Gratuito)",
                "https://pages.stern.nyu.edu/~adamodar/",
                16,
            ),
            (
                "Estudar Valuation (DCF, múltiplos e avaliação de empresas fechadas) para atuar em eventos de liquidez e M&A junto ao Corporate/Private.",
                "NYU Stern · Damodaran (Gratuito)",
                "https://pages.stern.nyu.edu/~adamodar/",
                14,
            ),
        ],
        None,
    ),
    (
        10,
        "2/2 · CFA® Program Level I — Preparação Estruturada (Subsídio Corporativo)",
        [
            (
                "Cobrir Quantitative Methods, Economics, Financial Statement Analysis e Corporate Issuers (base quant + balanços).",
                "CFA Institute (Pago · Buscar Subsídio)",
                "https://www.cfainstitute.org/programs/cfa-program",
                24,
            ),
            (
                "Cobrir Equity, Fixed Income, Derivatives, Alternative Investments, Portfolio Management e Ethics + mock exams oficiais.",
                "CFA Institute (Pago · Buscar Subsídio)",
                "https://www.cfainstitute.org/programs/cfa-program",
                36,
            ),
        ],
        {
            "role": "Prontidão Private Banking / Corporate / Elite Global",
            "description": "Combinação rara no mercado: histórico comercial bancário + CFP® + Valuation + trilha CFA® em curso.",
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

        # Empacota tarefas do mesmo curso em semanas de até 8h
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
