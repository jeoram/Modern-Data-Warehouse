import re
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
DBT_DIR = ROOT / "dbt"


class ProjectSmokeTests(unittest.TestCase):
    def test_sales_model_sources_are_declared(self):
        schema_text = (DBT_DIR / "models" / "marts" / "schema.yml").read_text(encoding="utf-8")
        sales_sql = (DBT_DIR / "models" / "marts" / "sales_by_region.sql").read_text(encoding="utf-8")

        source_matches = re.findall(r"source\('([^']+)', '([^']+)'\)", sales_sql)
        self.assertTrue(source_matches, "sales_by_region.sql should reference dbt sources")

        for source_name, table_name in source_matches:
            self.assertIn(f"name: {table_name}", schema_text)


if __name__ == "__main__":
    unittest.main()
