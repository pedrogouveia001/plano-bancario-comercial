# -*- coding: utf-8 -*-
"""Testes de invariantes do Plano Bancário Comercial."""
from __future__ import annotations

import json
import re
import unittest
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
WEEKS = json.loads((BASE_DIR / "data" / "comercial_weeks.json").read_text(encoding="utf-8"))
ROUTE = json.loads((BASE_DIR / "data" / "comercial_route.json").read_text(encoding="utf-8"))
INDEX_HTML = (BASE_DIR / "index.html").read_text(encoding="utf-8")


class TestPlanoBancarioComercial(unittest.TestCase):
    def test_unique_and_valid_task_ids(self) -> None:
        ids = [t["id"] for w in WEEKS for t in w["tasks"]]
        self.assertEqual(len(ids), len(set(ids)), "IDs de tarefas duplicados")
        for tid in ids:
            self.assertRegex(tid, r"^\d+_\d+$", f"ID fora do padrão esperado pelo tracker: {tid}")

    def test_all_tasks_have_https_links_and_positive_hours(self) -> None:
        for w in WEEKS:
            week_hours = 0
            for t in w["tasks"]:
                self.assertGreater(t["hours"], 0)
                self.assertLessEqual(t["hours"], 8)
                week_hours += t["hours"]
                self.assertTrue(
                    t["link"].startswith("https://"),
                    f"Link inválido na tarefa {t['id']}: {t['link']}",
                )
            self.assertLessEqual(week_hours, 8, f"Semana {w['id']} excede cap de 8h: {week_hours}h")

    def test_every_fase_has_intro_and_level(self) -> None:
        fases = {int(w["fase"][4:]) for w in WEEKS}
        intro_keys = {int(k) for k in ROUTE["intros"]}
        self.assertEqual(fases, intro_keys)
        level_fases = {p for lv in ROUTE["levels"].values() for p in lv["pilares"]}
        self.assertEqual(fases, level_fases)

    def test_html_contains_no_unresolved_placeholders(self) -> None:
        for placeholder in ("__WEEKS__", "__INTROS__", "__LEVELS__", "__STYLE__", "__SCRIPT__", "__KEY__"):
            self.assertNotIn(placeholder, INDEX_HTML)
        self.assertIn("Bank of America", INDEX_HTML)
        self.assertIn("University of Michigan", INDEX_HTML)
        self.assertIn("Wharton", INDEX_HTML)
        self.assertIn("Salesforce Trailhead", INDEX_HTML)
        self.assertIn("Sales Management Training", INDEX_HTML)
        self.assertIn("Gestão de Equipe de Vendas", INDEX_HTML)
        self.assertIn("ENAP", INDEX_HTML)
        self.assertIn("C-Pro R", INDEX_HTML)
        self.assertNotIn("Insper Educação Executiva", INDEX_HTML)
        self.assertNotIn("ABBC Educação Executiva", INDEX_HTML)
        self.assertNotIn("Certificação CFP®", INDEX_HTML)


if __name__ == "__main__":
    unittest.main()
