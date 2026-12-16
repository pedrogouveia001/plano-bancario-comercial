const DEFAULT_WEEKS = __WEEKS__;
const INTROS = __INTROS__;
const LEVELS = __LEVELS__;
const DEFAULT_START_DATE = "__START__";
const DEFAULT_WEEKLY_HOURS = __HOURS__;
const STORAGE_KEY = "__KEY__";
const CURRICULUM_VERSION = "2026-12-16-bancario-comercial-v2-budget";
const PRESETS = [5, 8, 10, 12, 15, 20];
const LEVEL_KEYS = Object.keys(LEVELS);
const LEVEL_VAR = { base: "var(--base)", pleno: "var(--pleno)", senior: "var(--senior)", staff: "var(--staff)" };
const MONTHS = ["Jan", "Fev", "Mar", "Abr", "Mai", "Jun", "Jul", "Ago", "Set", "Out", "Nov", "Dez"];

let state = freshState();
let schedule = [];
let taskWeek = new Map();   // id da tarefa -> semana do calendario
let view = "mod";
let lastRendered = null;
let sideCentered = null;

const $ = s => document.querySelector(s);
const levelOf = n => LEVEL_KEYS.find(k => LEVELS[k].pilares.includes(n));

function freshState() {
    return {
        startDate: DEFAULT_START_DATE,
        weeklyHours: DEFAULT_WEEKLY_HOURS,
        hideCompleted: false,
        recalcDate: DEFAULT_START_DATE,
        recalcDone: DEFAULT_WEEKS.flatMap(w => w.tasks).filter(t => t.completed).map(t => t.id),
        expanded: {},
        currentModule: null,
        weeks: JSON.parse(JSON.stringify(DEFAULT_WEEKS))
    };
}

// Tarefas que o plano ja traz concluidas (CS50, HackerRank...). Desmarca-las precisa ficar salvo a parte.
const PRE_DONE = new Set(DEFAULT_WEEKS.flatMap(w => w.tasks.filter(t => t.completed).map(t => t.id)));
const idList = v => Array.isArray(v) ? v.filter(x => typeof x === "string") : null;

// Aceita o formato novo ({completed: [ids]}) e o antigo ({weeks: [...]}).
// Valores vindos de arquivo importado nunca chegam crus ao DOM: datas e numeros sao validados aqui.
const ISO_DATE = /^\d{4}-\d{2}-\d{2}$/;
const validDate = v => typeof v === "string" && ISO_DATE.test(v) && !isNaN(new Date(v + "T00:00:00"));
const validHours = v => { const h = parseInt(v, 10); return h >= 1 && h <= 80 ? h : null; };

function applySavedState(saved) {
    const s = freshState();
    if (!saved || typeof saved !== "object") return s;
    s.startDate = validDate(saved.startDate) ? saved.startDate : s.startDate;
    s.weeklyHours = validHours(saved.weeklyHours) || s.weeklyHours;
    s.hideCompleted = saved.hideCompleted === true;
    s.recalcDate = validDate(saved.recalcDate) ? saved.recalcDate : null;
    s.recalcDone = idList(saved.recalcDone);   // null = salvo antes deste campo existir
    s.expanded = {};
    if (saved.expanded && typeof saved.expanded === "object") {
        Object.entries(saved.expanded).forEach(([k, v]) => { if (/^c\d+-\d+$/.test(k)) s.expanded[k] = v === true; });
    }
    s.currentModule = Number.isInteger(saved.currentModule) ? saved.currentModule : null;
    let ids = idList(saved.completed);
    if (!ids) {
        ids = [];
        (saved.weeks || []).forEach(w => (w.tasks || []).forEach(t => { if (t.completed) ids.push(t.id); }));
    }
    const done = new Set(ids), unchecked = new Set(idList(saved.unchecked) || []);
    // Concluida = marcada pelo usuario, ou pre-concluida pelo plano e nunca desmarcada.
    const migrating = saved.curriculumVersion !== CURRICULUM_VERSION;
    const migrateLegacy = !saved.curriculumVersion; // Splits já migrados continuam independentes.
    s.weeks.forEach(w => w.tasks.forEach(t => {
        t.completed = done.has(t.id) || (migrateLegacy && t.legacyId && done.has(t.legacyId)) ||
            (PRE_DONE.has(t.id) && !unchecked.has(t.id));
    }));
    resolveCredits(s.weeks);
    if (migrating) {
        s.currentModule = null;
        s.expanded = {};
        s.recalcDate = todayISO();
        s.recalcDone = s.weeks.flatMap(w => w.tasks).filter(t => t.completed).map(t => t.id);
    }
    if (s.recalcDate && !s.recalcDone) s.recalcDone = [...done];   // migracao: melhor aproximacao disponivel
    if (!s.recalcDate) s.recalcDone = [];
    return s;
}

function serializeState() {
    const completed = [], unchecked = [];
    state.weeks.forEach(w => w.tasks.forEach(t => {
        if (t.completed) completed.push(t.id);
        else if (PRE_DONE.has(t.id)) unchecked.push(t.id);
    }));
    return {
        startDate: state.startDate, weeklyHours: state.weeklyHours, hideCompleted: state.hideCompleted,
        recalcDate: state.recalcDate, recalcDone: state.recalcDone, expanded: state.expanded,
        currentModule: state.currentModule, curriculumVersion: CURRICULUM_VERSION, completed, unchecked
    };
}

function saveState() {
    try { localStorage.setItem(STORAGE_KEY, JSON.stringify(serializeState())); } catch (e) { /* armazenamento indisponivel: o progresso vale so nesta aba */ }
}

// ---------- calendario ----------
// Reempacota as tarefas em semanas com a carga escolhida. Uma semana nunca mistura pilares.
function packTasks(items, capacity) {
    const out = [];
    let cur = null;
    const flush = () => { if (cur && cur.tasks.length) out.push(cur); cur = null; };
    items.forEach(it => {
        if (cur && (cur.fase !== it.week.fase || cur.hours + it.task.hours > capacity)) flush();
        if (!cur) cur = { fase: it.week.fase, tasks: [], hours: 0 };
        cur.tasks.push(it.task);
        cur.hours += it.task.hours;
    });
    flush();
    return out;
}

function resolveCredits(weeks) {
    const tasks = new Map(weeks.flatMap(w => w.tasks).map(t => [t.id, t]));
    tasks.forEach(t => {
        if (t.creditFrom) t.completed = t.creditFrom.every(id => tasks.get(id)?.completed === true);
    });
}

function buildSchedule() {
    resolveCredits(state.weeks);
    const capacity = Math.max(1, state.weeklyHours || DEFAULT_WEEKLY_HOURS);
    const out = state.weeks.filter(w => w.preDone).map(w => ({ preDone: true, fase: w.fase, tasks: w.tasks }));
    const items = [];
    state.weeks.filter(w => !w.preDone).forEach(w => w.tasks.filter(t => !t.creditFrom).forEach(t => items.push({ task: t, week: w })));
    let base = state.startDate;
    if (state.recalcDate) {
        // Concluidas ate o recalculo saem do calendario; o resto recomeca na data do recalculo,
        // inclusive o que for concluido depois dela.
        const before = new Set(state.recalcDone);
        const wasDone = i => before.has(i.task.id) && i.task.completed;
        packTasks(items.filter(wasDone), capacity).forEach(w => out.push({ ...w, doneBeforeRecalc: true }));
        packTasks(items.filter(i => !wasDone(i)), capacity).forEach(w => out.push(w));
        base = state.recalcDate;
    } else {
        packTasks(items, capacity).forEach(w => out.push(w));
    }
    let cursor = new Date(base + "T00:00:00");
    const today = new Date();
    out.forEach((w, i) => {
        w.num = i + 1;
        if (w.preDone || w.doneBeforeRecalc) return;
        w.start = new Date(cursor);
        w.end = new Date(cursor); w.end.setDate(w.end.getDate() + 7);
        w.isActive = today >= w.start && today < w.end;
        cursor = w.end;
    });
    taskWeek = new Map();
    out.forEach(w => w.tasks.forEach(t => taskWeek.set(t.id, w)));
    return out;
}

const fmt = d => `${String(d.getDate()).padStart(2, "0")} ${MONTHS[d.getMonth()]} ${d.getFullYear()}`;
const fmtShort = d => `${String(d.getDate()).padStart(2, "0")} ${MONTHS[d.getMonth()]}`;

// ---------- modelo ----------
function modules() {
    resolveCredits(state.weeks);
    const map = new Map();
    state.weeks.forEach(w => {
        const n = parseInt(w.fase.slice(4), 10);
        if (!map.has(n)) {
            const intro = INTROS[n] || {};
            map.set(n, { n, fase: w.fase, nivel: levelOf(n), nome: intro.nome || w.faseLabel, intro, weeks: [], marco: null });
        }
        const m = map.get(n);
        m.weeks.push(w);
        if (w.marketMilestone) m.marco = typeof w.marketMilestone === "string"
            ? { role: w.marketMilestone, description: m.intro.porque || "" }
            : w.marketMilestone;
    });
    const list = [...map.values()].sort((a, b) => a.n - b.n);
    list.forEach(m => {
        m.tasks = m.weeks.flatMap(w => w.tasks);
        m.hours = m.tasks.reduce((a, t) => a + t.hours, 0);
        m.doneHours = m.tasks.filter(t => t.completed).reduce((a, t) => a + t.hours, 0);
        m.pct = m.hours ? m.doneHours / m.hours : 0;
    });
    return list;
}

// Cursos = tarefas consecutivas do mesmo curso dentro do modulo (a chave usa o id da 1a tarefa).
function courses(m) {
    const out = [];
    m.weeks.forEach(w => w.tasks.forEach(t => {
        const count = t.courseCount || Math.max(...m.tasks.filter(x => x.formationId === t.formationId).map(x => x.courseIndex || 0));
        const course = t.course || w.title;
        const title = t.formationId && t.courseIndex && count ? `${t.courseIndex}/${count} · ${course}` : course, g = out[out.length - 1];
        if (g && g.title === title) g.tasks.push(t);
        else out.push({ key: "c" + t.id.replace("_", "-"), title, tasks: [t] });
    }));
    return out;
}

function withParts(tasks) {
    const tot = {}, k = {};
    tasks.forEach(t => { tot[t.text] = (tot[t.text] || 0) + 1; });
    return tasks.map(t => ({ t, part: tot[t.text] > 1 ? `parte ${(k[t.text] = (k[t.text] || 0) + 1)} de ${tot[t.text]}` : "" }));
}

function courseDates(g) {
    if (g.tasks.every(t => t.creditFrom)) return "aproveitamento da formação anterior · sem horas adicionais";
    const ws = g.tasks.map(t => taskWeek.get(t.id)).filter(Boolean);
    if (ws.some(w => w.preDone)) return "concluído antes do plano";
    if (ws.length && ws.every(w => w.doneBeforeRecalc)) return "concluído antes do recálculo";
    const dated = ws.filter(w => w.start);
    if (!dated.length) return "";
    const s = dated[0].start, e = dated[dated.length - 1].end;
    return s.getFullYear() === e.getFullYear() ? `${fmtShort(s)} – ${fmt(e)}` : `${fmt(s)} – ${fmt(e)}`;
}

function milestones(mods) {
    const ms = mods.filter(m => m.marco);
    let atual = null, proximo = ms[0] || null;
    for (let i = 0; i < ms.length; i++) {
        if (ms[i].tasks.every(t => t.completed)) { atual = ms[i]; proximo = ms[i + 1] || null; } else break;
    }
    return { atual, proximo };
}

// ---------- render ----------
function ring(f) {
    const C = 2 * Math.PI * 13;
    return `<svg class="ring" viewBox="0 0 34 34" aria-hidden="true"><circle class="bg" cx="17" cy="17" r="13"/><circle class="fg" cx="17" cy="17" r="13" stroke-dasharray="${C}" stroke-dashoffset="${C}" data-off="${C * (1 - f)}"/></svg>`;
}
function animateRings(root) {
    requestAnimationFrame(() => requestAnimationFrame(() => root.querySelectorAll(".fg").forEach(c => { c.style.strokeDashoffset = c.dataset.off; })));
}

function render() {
    schedule = buildSchedule();
    const mods = modules();
    if (!state.currentModule || !mods.some(m => m.n === state.currentModule)) {
        state.currentModule = (mods.find(m => m.pct < 1) || mods[0]).n;
    }
    renderTop(mods);
    if (view === "map") renderMap(mods); else { renderSide(mods); renderModule(mods); }
    saveState();
}

function renderTop(mods) {
    const xp = $("#xp"), lg = $("#xpLegend");
    xp.innerHTML = ""; lg.innerHTML = "";
    LEVEL_KEYS.forEach(k => {
        const ms = mods.filter(m => m.nivel === k), tot = ms.reduce((a, m) => a + m.hours, 0), d = ms.reduce((a, m) => a + m.doneHours, 0);
        const seg = document.createElement("div");
        seg.className = "xp-seg"; seg.style.flex = tot; seg.style.setProperty("--c", LEVEL_VAR[k]);
        seg.title = `${LEVELS[k].nome}: ${d}h de ${tot}h`;
        seg.innerHTML = "<i></i>";
        xp.appendChild(seg);
        requestAnimationFrame(() => requestAnimationFrame(() => { seg.firstChild.style.width = (tot ? 100 * d / tot : 0) + "%"; }));
        lg.insertAdjacentHTML("beforeend", `<span>${LEVELS[k].nome} <b>${tot ? Math.round(100 * d / tot) : 0}%</b></span>`);
    });
    xp.setAttribute("aria-label", "Progresso por degrau: " + lg.textContent);
}

function summaryHTML(mods) {
    const tot = mods.reduce((a, m) => a + m.hours, 0), d = mods.reduce((a, m) => a + m.doneHours, 0);
    const pend = schedule.filter(w => w.end && w.tasks.some(t => !t.completed));
    const last = pend[pend.length - 1];
    const { atual, proximo } = milestones(mods);
    return `<div class="summary">
        <div class="row"><span>Progresso</span><b>${Math.round(100 * d / tot)}% · ${d}h de ${tot}h</b></div>
        <div class="row"><span>Término previsto</span><b>${last ? fmt(last.end) : "Concluído"}</b></div>
        <div class="row"><span>Ritmo</span><b>${state.weeklyHours}h por semana</b></div>
        <div class="now">${atual ? "✓ " + atual.marco.role : "Nenhum marco atingido ainda"}</div>
        <div class="next">${proximo ? `Próximo: ${proximo.marco.role} (P${proximo.n})` : "Todos os marcos atingidos."}</div>
        <button type="button" data-open-settings>Ajustar ritmo e prazo</button>
    </div>`;
}

function renderSide(mods) {
    const side = $("#side");
    side.innerHTML = summaryHTML(mods) + LEVEL_KEYS.map(k => {
        const ms = mods.filter(m => m.nivel === k);
        return `<section class="lv" style="--c:${LEVEL_VAR[k]}" aria-label="${LEVELS[k].nome}">
            <div class="lv-h"><strong>${LEVELS[k].nome}</strong><small>${ms.reduce((a, m) => a + m.hours, 0)}h</small></div>
            ${ms.map(m => `<button class="mod" data-n="${m.n}" aria-current="${m.n === state.currentModule}">${ring(m.pct)}<span class="nm"><small>P${m.n}</small>${m.nome}</span><span class="h">${m.hours}h</span></button>`).join("")}
        </section>`;
    }).join("");
    side.querySelectorAll(".mod").forEach(b => b.onclick = () => openModule(+b.dataset.n));
    side.querySelector("[data-open-settings]").onclick = openSettings;
    animateRings(side);
    // No mobile o menu vira uma faixa horizontal: centraliza o modulo atual so quando ele muda.
    const cur = side.querySelector('[aria-current="true"]');
    if (cur && sideCentered !== state.currentModule && window.matchMedia("(max-width:980px)").matches) {
        side.scrollLeft = cur.offsetLeft - (side.clientWidth - cur.offsetWidth) / 2;
    }
    sideCentered = state.currentModule;
}

function renderModule(mods) {
    const i = mods.findIndex(m => m.n === state.currentModule), m = mods[i], lv = LEVELS[m.nivel];
    document.documentElement.style.setProperty("--lvl", LEVEL_VAR[m.nivel]);
    const fresh = lastRendered !== m.n;
    lastRendered = m.n;
    const gs = courses(m);
    const next = gs.find(g => g.tasks.some(t => !t.completed));
    const activeIds = new Set((schedule.find(w => w.isActive) || { tasks: [] }).tasks.map(t => t.id));
    const nDone = m.tasks.filter(t => t.completed).length;
    const intro = m.intro;
    const isOpen = g => state.expanded[g.key] !== undefined ? !!state.expanded[g.key] : g === next;
    const marcoOk = m.marco && m.tasks.every(t => t.completed);

    const courseHTML = gs.map(g => {
        const tasks = state.hideCompleted ? g.tasks.filter(t => !t.completed) : g.tasks;
        if (!tasks.length) return "";
        const gd = g.tasks.filter(t => t.completed).length;
        const active = g.tasks.some(t => activeIds.has(t.id));
        const dates = courseDates(g);
        return `<div class="course ${active ? "active" : ""}" id="${g.key}" ${isOpen(g) ? "data-open" : ""}>
            <button type="button" aria-expanded="${isOpen(g)}" aria-controls="${g.key}-b">
                <span class="c-t">${g.title}${active ? '<span class="now">ESTA SEMANA</span>' : ""}<small>${dates}</small></span>
                <span class="c-p">${gd}/${g.tasks.length} · ${g.tasks.reduce((a, t) => a + t.hours, 0)}h</span>
                <span class="chev" aria-hidden="true">▾</span>
            </button>
            <div class="c-body" id="${g.key}-b"><div>${withParts(tasks).map(({ t, part }) => `
                <div class="task ${t.completed ? "done" : ""}">
                    <input type="checkbox" class="chk" id="t-${t.id}" data-id="${t.id}" ${t.completed ? "checked" : ""}>
                    <div><label for="t-${t.id}" class="tx">${t.text}${part ? ` <span class="pt">· ${part}</span>` : ""}</label>
                        <div class="meta">${t.link ? `<a class="pill" href="${t.link}" target="_blank" rel="noopener">${t.platform} ↗</a>` : `<span class="pill">${t.platform}</span>`}</div></div>
                    <span class="hr">${t.hours}h</span>
                </div>`).join("")}</div></div>
        </div>`;
    }).join("");

    $("#main").innerHTML = `<div class="${fresh ? "in" : ""}">
        <section class="hero" aria-labelledby="modTitle">
            <div class="eyebrow">${lv.nome.toUpperCase()} · MÓDULO P${m.n} · ${i + 1} DE ${mods.length}</div>
            <h1 id="modTitle">${m.nome}</h1>
            <div class="stats"><span class="stat">${m.hours}h</span><span class="stat">${gs.length} ${gs.length === 1 ? 'curso / trilha' : 'cursos / trilhas'}</span><span class="stat">${nDone}/${m.tasks.length} tarefas</span><span class="stat">${Math.round(m.pct * 100)}% concluído</span></div>
            ${next ? `<a class="cta" href="#${next.key}" data-goto="${next.key}">Continuar: ${next.title.length > 52 ? next.title.slice(0, 50) + "…" : next.title} →</a>` : `<span class="cta">Módulo concluído ✓</span>`}
            <div class="hero-nav"><button type="button" data-step="-1" aria-label="Módulo anterior" ${i === 0 ? "disabled" : ""}>←</button><button type="button" data-step="1" aria-label="Próximo módulo" ${i === mods.length - 1 ? "disabled" : ""}>→</button></div>
        </section>
        <div class="intro">
            <article class="card"><h3>O que é</h3><p>${intro.oque || ""}</p></article>
            <article class="card"><h3>Por que importa</h3><p>${intro.porque || ""}</p></article>
            <article class="card"><h3>Você sai sabendo</h3><ul>${(intro.sai || []).map(s => `<li>${s}</li>`).join("")}</ul></article>
        </div>
        ${m.marco ? `<div class="marco ${marcoOk ? "ok" : ""}"><div class="flag" aria-hidden="true">${marcoOk ? "✓" : "⚑"}</div><div><b>${marcoOk ? "Marco atingido" : "Marco"}: ${m.marco.role}</b><span>${m.marco.description}</span></div></div>` : ""}
        <div>
            <div class="syl-h"><h2>Conteúdo do módulo</h2><label class="toggle"><input type="checkbox" id="hideDone" ${state.hideCompleted ? "checked" : ""}> Ocultar concluídas</label></div>
            ${courseHTML || `<div class="empty">Tudo concluído neste módulo. Desmarque "Ocultar concluídas" para rever as tarefas.</div>`}
        </div>
    </div>`;

    const main = $("#main");
    main.querySelectorAll(".course>button").forEach(b => b.onclick = () => {
        const c = b.parentElement, open = !c.hasAttribute("data-open");
        c.toggleAttribute("data-open", open); b.setAttribute("aria-expanded", open);
        state.expanded[c.id] = open; saveState();
    });
    main.querySelectorAll(".chk").forEach(c => c.onchange = () => toggleTask(c.dataset.id, c.checked));
    main.querySelectorAll("[data-step]").forEach(b => b.onclick = () => openModule(mods[i + +b.dataset.step].n));
    main.querySelector("#hideDone").onchange = e => { state.hideCompleted = e.target.checked; render(); };
    const go = main.querySelector("[data-goto]");
    if (go) go.onclick = e => {
        e.preventDefault();
        const c = document.getElementById(go.dataset.goto);
        if (!c.hasAttribute("data-open")) c.querySelector("button").click();
        c.scrollIntoView({ behavior: "smooth", block: "start" });
    };
}

function renderMap(mods) {
    const cur = state.currentModule;
    let html = '<div class="road">', side = 0;
    LEVEL_KEYS.forEach(k => {
        html += `<div class="road-lv" style="--c:${LEVEL_VAR[k]}"><span>${LEVELS[k].nome} · ${LEVELS[k].meta}</span></div>`;
        mods.filter(m => m.nivel === k).forEach(m => {
            html += `<div class="node ${side++ % 2 ? "r" : "l"} ${m.pct >= 1 ? "full" : ""} ${m.n === cur ? "cur" : ""}" style="--c:${LEVEL_VAR[k]}">
                <button type="button" data-n="${m.n}">${ring(m.pct)}<span class="t">${m.nome}<small>${(m.intro.oque || "").split(". ")[0].replace(/\.$/, "")}.</small></span><span class="n">P${m.n}</span></button></div>`;
        });
    });
    $("#map").innerHTML = html + "</div>";
    $("#map").querySelectorAll(".node button").forEach(b => b.onclick = () => { setView("mod"); openModule(+b.dataset.n); });
    animateRings($("#map"));
}

// ---------- acoes ----------
function openModule(n) {
    state.currentModule = n;
    render();
    window.scrollTo({ top: 0, behavior: window.matchMedia("(prefers-reduced-motion: reduce)").matches ? "auto" : "smooth" });
}

function toggleTask(id, checked) {
    for (const w of state.weeks) {
        const t = w.tasks.find(x => x.id === id);
        if (t) { t.completed = checked; break; }
    }
    // Se a tarefa sumir (ocultar concluidas), o foco vai para a proxima do curso ou para o cabecalho dele.
    const box = document.getElementById("t-" + id);
    const course = box && box.closest(".course");
    const nextBox = box && [...course.querySelectorAll(".chk")].find(c => c.compareDocumentPosition(box) & Node.DOCUMENT_POSITION_PRECEDING);
    const courseId = course && course.id, nextId = nextBox && nextBox.id;
    render();
    const target = document.getElementById("t-" + id) || (nextId && document.getElementById(nextId))
        || (courseId && document.querySelector(`#${courseId} > button`)) || document.getElementById("modTitle");
    if (target) { if (target.id === "modTitle") target.tabIndex = -1; target.focus({ preventScroll: true }); }
}

function setView(v) {
    view = v;
    $("#shell").hidden = v === "map";
    $("#map").hidden = v !== "map";
    $("#tabMod").setAttribute("aria-pressed", v === "mod");
    $("#tabMap").setAttribute("aria-pressed", v === "map");
    lastRendered = null;
    render();
    window.scrollTo({ top: 0 });
}

function openSettings() {
    syncSettings();
    $("#settings").showModal();
}

function syncSettings() {
    const mods = modules();
    const tot = mods.reduce((a, m) => a + m.hours, 0), d = mods.reduce((a, m) => a + m.doneHours, 0);
    const pend = schedule.filter(w => w.end && w.tasks.some(t => !t.completed));
    const last = pend[pend.length - 1];
    $("#startDate").value = state.startDate;
    $("#weeklyHours").value = state.weeklyHours;
    $("#presets").innerHTML = PRESETS.map(h => `<button type="button" data-h="${h}" aria-pressed="${h === state.weeklyHours}">${h}h</button>`).join("");
    $("#presets").querySelectorAll("button").forEach(b => b.onclick = () => setHours(+b.dataset.h));
    $("#kpis").innerHTML = `
        <div class="kpi"><span>Progresso geral</span><b>${Math.round(100 * d / tot)}%</b></div>
        <div class="kpi"><span>Horas</span><b>${d}h de ${tot}h</b></div>
        <div class="kpi"><span>Semanas pendentes</span><b>${pend.length} a ${state.weeklyHours}h</b></div>
        <div class="kpi"><span>Término previsto</span><b>${last ? fmt(last.end) : "Concluído"}</b></div>`;
    $("#recalcInfo").textContent = state.recalcDate
        ? `Recalculado em ${fmt(new Date(state.recalcDate + "T00:00:00"))}. Alterar a data de início volta ao cronograma original.`
        : "As tarefas concluídas saem do calendário e as pendentes recomeçam hoje.";
}

function setHours(v) {
    const h = validHours(v);
    if (!h) { syncSettings(); return; }
    state.weeklyHours = h;
    render(); syncSettings();
}

function todayISO() {
    const d = new Date();
    return `${d.getFullYear()}-${String(d.getMonth() + 1).padStart(2, "0")}-${String(d.getDate()).padStart(2, "0")}`;
}

function exportData() {
    const a = document.createElement("a");
    a.href = "data:text/json;charset=utf-8," + encodeURIComponent(JSON.stringify(serializeState()));
    a.download = "plano_bancario_comercial_backup.json";
    document.body.appendChild(a); a.click(); a.remove();
}

function importData(file) {
    const reader = new FileReader();
    reader.onload = e => {
        try {
            const imported = JSON.parse(e.target.result);
            if (!Array.isArray(imported.completed) && !Array.isArray(imported.weeks)) { alert("Arquivo inválido: não contém o progresso do plano."); return; }
            state = applySavedState(imported);
            render(); syncSettings();
            alert("Progresso importado.");
        } catch (err) { alert("Não foi possível ler o arquivo JSON."); }
    };
    reader.readAsText(file);
}

// ---------- tema ----------
function initTheme() {
    let saved = null;
    try { saved = localStorage.getItem("theme"); } catch (e) { /* sem armazenamento: segue o sistema */ }
    if (saved === "light" || saved === "dark") document.documentElement.dataset.theme = saved;
}
function toggleTheme() {
    const root = document.documentElement;
    const dark = root.dataset.theme ? root.dataset.theme === "dark" : window.matchMedia("(prefers-color-scheme: dark)").matches;
    root.dataset.theme = dark ? "light" : "dark";
    try { localStorage.setItem("theme", root.dataset.theme); } catch (e) { /* tema vale so nesta aba */ }
}

function initApp() {
    initTheme();
    let saved = null;
    try { saved = localStorage.getItem(STORAGE_KEY); } catch (e) { /* sem armazenamento */ }
    if (saved) {
        try { state = applySavedState(JSON.parse(saved)); }
        catch (e) {
            // Nao sobrescreve em silencio: guarda o texto ilegivel e avisa.
            const backup = `${STORAGE_KEY}_ilegivel_${todayISO()}`;
            try { localStorage.setItem(backup, saved); } catch (err) { /* sem espaco: o aviso ainda aparece */ }
            $("#notice").hidden = false;
            $("#noticeText").textContent = `O progresso salvo neste navegador estava ilegível e o plano abriu do zero. O conteúdo original foi guardado em "${backup}". Se você tem um backup exportado, use Ritmo e prazo → Importar progresso.`;
        }
    }
    $("#noticeClose").onclick = () => { $("#notice").hidden = true; };
    $("#tabMod").onclick = () => setView("mod");
    $("#tabMap").onclick = () => setView("map");
    $("#themeBtn").onclick = toggleTheme;
    $("#settingsBtn").onclick = openSettings;
    $("#closeSettings").onclick = () => $("#settings").close();
    $("#startDate").onchange = e => { if (validDate(e.target.value)) { state.startDate = e.target.value; state.recalcDate = null; state.recalcDone = []; render(); syncSettings(); } };
    $("#weeklyHours").onchange = e => setHours(parseInt(e.target.value, 10));
    $("#recalcBtn").onclick = () => {
        state.recalcDate = todayISO();
        state.recalcDone = state.weeks.flatMap(w => w.tasks.filter(t => t.completed).map(t => t.id));
        render(); syncSettings();
    };
    $("#exportBtn").onclick = exportData;
    $("#importBtn").onclick = () => $("#importFile").click();
    $("#importFile").onchange = e => { if (e.target.files[0]) importData(e.target.files[0]); e.target.value = ""; };
    $("#resetBtn").onclick = () => {
        if (confirm("Resetar o progresso? Todas as tarefas serão desmarcadas e o ritmo volta ao padrão.")) { state = freshState(); render(); syncSettings(); }
    };
    const q = new URLSearchParams(location.search);
    if (q.get("m")) state.currentModule = +q.get("m");
    setView(q.get("v") === "map" ? "map" : "mod");
}

window.addEventListener("DOMContentLoaded", initApp);
