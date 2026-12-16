# -*- coding: utf-8 -*-
"""Compila index.html autocontido (layout Campus v6) a partir de data/comercial_weeks.json."""
from __future__ import annotations

import json
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
SRC_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"

route = json.loads((DATA_DIR / "comercial_route.json").read_text(encoding="utf-8"))
INTROS = {int(k): v for k, v in route["intros"].items()}
NIVEIS = route["levels"]
WEEKS = json.loads((DATA_DIR / "comercial_weeks.json").read_text(encoding="utf-8"))

TOTAL_HOURS = sum(t["hours"] for w in WEEKS for t in w["tasks"])
TOTAL_WEEKS = len(WEEKS)
TOTAL_PILARES = len({w["fase"] for w in WEEKS})
DEFAULT_START_DATE = "2026-12-16"
DEFAULT_WEEKLY_HOURS = 8
STORAGE_KEY = "plano_bancario_comercial_v1"

missing = sorted({int(w["fase"][4:]) for w in WEEKS} - set(INTROS))
if missing:
    raise SystemExit(f"comercial_route.json sem introducao para os pilares: {missing}")

script = (
    (SRC_DIR / "tracker.js")
    .read_text(encoding="utf-8")
    .replace("__WEEKS__", json.dumps(WEEKS, ensure_ascii=False))
    .replace("__INTROS__", json.dumps(INTROS, ensure_ascii=False))
    .replace("__LEVELS__", json.dumps(NIVEIS, ensure_ascii=False))
    .replace("__START__", DEFAULT_START_DATE)
    .replace("__HOURS__", str(DEFAULT_WEEKLY_HOURS))
    .replace("__KEY__", STORAGE_KEY)
)
style = (SRC_DIR / "tracker.css").read_text(encoding="utf-8")

ICON_SUN_MOON = (
    '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" '
    'aria-hidden="true"><path d="M21 12.8A9 9 0 1 1 11.2 3a7 7 0 0 0 9.8 9.8z"/></svg>'
)
ICON_SLIDERS = (
    '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" '
    'aria-hidden="true"><path d="M4 6h10M18 6h2M4 12h4M12 12h8M4 18h12M20 18h0"/><circle cx="16" cy="6" r="2"/>'
    '<circle cx="10" cy="12" r="2"/><circle cx="18" cy="18" r="2"/></svg>'
)

html = """<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Plano Bancário Comercial · Pedro</title>
<meta name="description" content="Trilha enxuta e de baixo custo para a área comercial bancária em Recife: cursos gratuitos com certificado (ANBIMA Edu, B3 Educação, Sebrae, Fundação Bradesco, FGV, Santander, HubSpot, Damodaran), pagos opcionais até R$ 200/mês e certificações ANBIMA 2026 (CPA, C-Pro R, C-Pro I). __PILARES__ módulos, __HORAS__ horas estimadas.">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:opsz,wght@12..96,500;12..96,700;12..96,800&family=Figtree:wght@400;500;600;700&family=JetBrains+Mono:wght@500;700&display=swap" rel="stylesheet">
<style>
__STYLE__
.top-in{flex-wrap:wrap}
.xp-legend{flex-wrap:wrap;white-space:normal}
.plan-context{max-width:1440px;margin:auto;padding:18px 24px 0}
.plan-context details{padding:14px;border:1px solid var(--line);border-radius:var(--r);background:var(--card)}
.plan-context summary{cursor:pointer}
.plan-context p{font-size:14px;line-height:1.5;margin-top:6px}
</style>
</head>
<body>
<header class="top"><div class="top-in">
  <div class="brand">Bancário Comercial <span>· Pedro</span></div>
  <div class="xp" id="xp" role="img"></div>
  <div class="xp-legend" id="xpLegend" aria-hidden="true"></div>
  <div class="tabs" role="group" aria-label="Visualização">
    <button type="button" id="tabMod" aria-pressed="true">Módulos</button>
    <button type="button" id="tabMap" aria-pressed="false">Roadmap</button>
  </div>
  <button type="button" class="icon-btn" id="settingsBtn" aria-label="Ritmo e prazo" title="Ritmo e prazo">__ICON_SLIDERS__</button>
  <button type="button" class="icon-btn" id="themeBtn" aria-label="Alternar tema claro ou escuro" title="Tema">__ICON_THEME__</button>
</div></header>
<div class="notice" id="notice" role="alert" hidden><p id="noticeText"></p><button type="button" class="btn" id="noticeClose">Entendi</button></div>

<section class="plan-context" aria-label="Objetivo e prioridades"><details>
  <summary><strong>Entrar na área comercial bancária em Recife com orçamento enxuto</strong> · prioridades e teto de gasto</summary>
  <p><strong>Regra de caixa:</strong> prioridade absoluta para cursos <strong>100% gratuitos com certificado</strong> (ANBIMA Edu, B3 Educação, Sebrae, Fundação Bradesco, FGV Online, Santander Open Academy, Banco Central, HubSpot Academy e Damodaran). Qualquer pago opcional respeita o teto de <strong>até R$ 200/mês</strong> (TopInvest Simulados R$ 39,90/mês ou Saint Paul LIT ~R$ 98–129/mês).</p>
  <p><strong>Mínimo para entrar no banco (Degraus 1 e 2):</strong> taxas oficiais da <strong>CPA (R$ 225)</strong> + <strong>C-Pro R (R$ 500)</strong> = <strong>R$ 725 no total</strong> + trilha gratuita completa + funil ativo em cooperativas e bancos privados de Recife. <strong>C-Pro I (R$ 500)</strong> e <strong>CFP®</strong> entram pós-ingresso (preferencialmente com reembolso do banco).</p>
  <p class="hint">Nunca deixe curso livre atrasar CPA ou C-Pro R. Ajuste a carga semanal (padrão 8h/sem) no botão de configurações para recalcular todas as datas automaticamente.</p>
</details></section>

<div class="shell" id="shell">
  <aside class="side" id="side" aria-label="Módulos"></aside>
  <main class="main" id="main"></main>
</div>
<div class="mapwrap" id="map" hidden></div>

<dialog id="settings" aria-labelledby="settingsTitle">
  <div class="dlg-h"><h2 id="settingsTitle">Ritmo e prazo</h2><button type="button" class="icon-btn" id="closeSettings" aria-label="Fechar">×</button></div>
  <div class="dlg-b">
    <div class="kpis" id="kpis"></div>
    <div class="fld"><label for="weeklyHours">Horas semanais disponíveis para este plano</label>
      <div class="presets" id="presets"></div>
      <input type="number" id="weeklyHours" min="1" max="80" step="1"></div>
    <div class="fld"><label for="startDate">Data de início</label><input type="date" id="startDate"></div>
    <div><div class="actions"><button type="button" class="btn primary" id="recalcBtn">Recalcular a partir de hoje</button></div>
      <p class="hint" id="recalcInfo"></p></div>
    <div class="actions">
      <button type="button" class="btn" id="exportBtn">Exportar progresso</button>
      <button type="button" class="btn" id="importBtn">Importar progresso</button>
      <button type="button" class="btn danger" id="resetBtn">Resetar progresso</button>
      <input type="file" id="importFile" accept="application/json,.json" hidden>
    </div>
  </div>
</dialog>

<script>
__SCRIPT__
</script>
</body>
</html>
"""

html = (
    html.replace("__STYLE__", style)
    .replace("__ICON_SLIDERS__", ICON_SLIDERS)
    .replace("__ICON_THEME__", ICON_SUN_MOON)
    .replace("__PILARES__", str(TOTAL_PILARES))
    .replace("__HORAS__", str(TOTAL_HOURS))
    .replace("__SCRIPT__", script)
)

out_path = BASE_DIR / "index.html"
out_path.write_text(html, encoding="utf-8")

print("HTML compilado:", len(html), "bytes")
print("Semanas:", TOTAL_WEEKS, "| Horas:", TOTAL_HOURS, "| Módulos:", TOTAL_PILARES)
