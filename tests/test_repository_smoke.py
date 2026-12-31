from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]


class RepositorySmoke(unittest.TestCase):
    def test_entrypoint(self):
        import ast

        path = ROOT / "N100/src/etl/validator.py"
        source = path.read_text(encoding="utf-8-sig")
        tree = ast.parse(source)
        compile(tree, str(path), "exec")
        names = {getattr(item, "name", None) for item in tree.body}
        names.update(item.id for item in ast.walk(tree) if isinstance(item, ast.Name) and isinstance(item.ctx, ast.Store))
        self.assertIn("validate_frames", names)

    def test_python_sources_compile(self):
        for relative in (
            'N100/pages/01_home.py',
            'N100/pages/02_profile.py',
            'N100/pages/03_screener.py',
            'N100/pages/04_peers.py',
            'N100/pages/05_trends.py',
            'N100/pages/06_sectors.py',
            'N100/pages/07_capital.py',
            'N100/pages/08_reports.py',
            'N100/src/__init__.py',
            'N100/src/analytics/__init__.py',
            'N100/src/analytics/cagr.py',
            'N100/src/analytics/cashflow_kpis.py',
            'N100/src/analytics/clustering.py',
            'N100/src/analytics/peer.py',
            'N100/src/analytics/ratios.py',
            'N100/src/analytics/valuation.py',
            'N100/src/api/__init__.py',
            'N100/src/api/main.py',
            'N100/src/api/routers/__init__.py',
            'N100/src/common.py',
            'N100/src/dashboard/__init__.py',
            'N100/src/dashboard/app.py',
            'N100/src/dashboard/utils/__init__.py',
            'N100/src/dashboard/utils/db.py',
            'N100/src/etl/__init__.py',
            'N100/src/etl/loader.py',
            'N100/src/etl/normaliser.py',
            'N100/src/etl/validator.py',
            'N100/src/nlp/__init__.py',
            'N100/src/nlp/parser.py',
            'N100/src/nlp/pros_cons_generator.py',
            'N100/src/reports/__init__.py',
            'N100/src/reports/batch_generate.py',
            'N100/src/reports/portfolio_summary.py',
            'N100/src/reports/sector_report.py',
            'N100/src/reports/sprint3_reports.py',
            'N100/src/reports/tearsheet.py',
            'N100/src/screener/__init__.py',
            'N100/src/screener/engine.py',
            'N100/src/sprint5.py',
            'N100/tests/__init__.py',
            'N100/tests/api/test_api_contract.py',
            'N100/tests/etl/__init__.py',
            'N100/tests/etl/test_loader.py',
            'N100/tests/etl/test_normalise.py',
            'N100/tests/kpi/test_clustering.py',
            'N100/tests/kpi/test_ratios.py',
            'N100/tests/sprint3/__init__.py',
            'N100/tests/sprint3/test_sprint3.py',
            'N100/tests/test_sprint5.py',
            'capstone_project/scripts/compute_metrics.py',
            'capstone_project/scripts/etl_pipeline.py',
            'capstone_project/scripts/live_nav_fetch.py',
            'capstone_project/scripts/recommender.py',
        ):
            with self.subTest(path=relative):
                compile((ROOT / relative).read_bytes(), relative, "exec")


if __name__ == "__main__":
    unittest.main()
