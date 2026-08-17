from pathlib import Path
import re
import sys

root = Path(__file__).resolve().parents[1]
required = [
    'databricks.yml', 'resources/01_unity_catalog.yml', 'resources/02_jobs.yml', 'resources/03_pipeline.yml',
    'src/lakehouse_lab/jobs/bootstrap.py', 'src/lakehouse_lab/jobs/bronze.py', 'src/lakehouse_lab/jobs/silver.py',
    'src/lakehouse_lab/jobs/gold.py', 'src/lakehouse_lab/jobs/semantic.py', 'src/pipelines/quality_pipeline.py',
    'sql/semantic/sales_metric_view.sql', 'docs/16-monitoring.md', 'docs/17-troubleshooting.md'
]
missing = [x for x in required if not (root / x).exists()]
if missing:
    print('Missing:', *missing, sep='\n - ')
    sys.exit(1)

try:
    import yaml
    active = [root / 'databricks.yml', *sorted((root / 'resources').glob('*.yml'))]
    for p in active:
        yaml.safe_load(p.read_text())
except ImportError:
    print('PyYAML not installed; YAML parse check skipped.')

job = (root / 'resources/02_jobs.yml').read_text()
if 'package_name: lakehouse_lab' not in job:
    raise SystemExit('Wheel job package_name does not match Python distribution/package.')
if re.search(r'package_name:\s+databricks_enterprise', job):
    raise SystemExit('Old mismatched package_name found.')

bundle = (root / 'databricks.yml').read_text()
if "databricks_cli_version: '>= 1.3.0'" not in bundle:
    raise SystemExit('Bundle CLI floor should cover current direct engine + optional Genie resource workflow.')

readme = (root / 'README.md').read_text()
if '-p databricks-free --var' in readme:
    raise SystemExit('README still mixes --profile and --target in bundle examples.')

print(f'Repository static validation OK ({len(list(root.rglob("*")))} paths).')
