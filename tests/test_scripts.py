import csv, subprocess, sys, tempfile, unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
HEADER=["source","source_url","collected_at","title_raw","function","seniority","industry","company_type","location","salary_raw","salary_min","salary_max","salary_currency","salary_period","salary_basis","salary_disclosed","dedupe_key","parse_status","evidence_strength"]
def write(rows):
    f=tempfile.NamedTemporaryFile("w",newline="",suffix=".csv",delete=False,encoding="utf-8")
    w=csv.DictWriter(f,fieldnames=HEADER); w.writeheader(); w.writerows(rows); f.close(); return f.name
def row(**kw):
    base=dict(source="synthetic",source_url="https://example.invalid/1",collected_at="2026-12-18",title_raw="Plant Manager",function="Manufacturing",seniority="Manager",industry="Industrial",company_type="FDI",location="Bắc Ninh",salary_raw="60-80",salary_min="60",salary_max="80",salary_currency="VND million",salary_period="month",salary_basis="gross",salary_disclosed="true",dedupe_key="k1",parse_status="verified",evidence_strength="weak")
    base.update(kw); return base
class TestScripts(unittest.TestCase):
    def run_script(self,name,path):
        return subprocess.run([sys.executable,str(ROOT/"scripts"/name),path],capture_output=True,text=True)
    def test_validator_accepts_synthetic(self):
        r=self.run_script("validate_jobs_csv.py",str(ROOT/"examples/synthetic-jobs.csv")); self.assertEqual(r.returncode,0,r.stdout+r.stderr)
    def test_validator_rejects_bad_row(self):
        p=write([row(source_url="not-url",collected_at="not-date",salary_disclosed="maybe",parse_status="bad")])
        r=self.run_script("validate_jobs_csv.py",p); self.assertEqual(r.returncode,1); self.assertIn("INVALID",r.stdout)
    def test_validator_rejects_duplicate_and_hidden_salary_values(self):
        p=write([row(),row(source_url="https://example.invalid/2",salary_disclosed="false")])
        r=self.run_script("validate_jobs_csv.py",p); self.assertEqual(r.returncode,1); self.assertIn("duplicate dedupe_key",r.stdout); self.assertIn("hidden salary",r.stdout)
    def test_salary_labels_small_sample_and_missing(self):
        p=write([row(),row(source_url="https://example.invalid/2",dedupe_key="k2",salary_raw="Negotiable",salary_min="",salary_max="",salary_disclosed="false")])
        r=self.run_script("salary_benchmark.py",p); self.assertEqual(r.returncode,0); self.assertIn("disclosure=50.0%",r.stdout); self.assertIn("exploratory_n<30",r.stdout); self.assertIn("midpoint_estimate_median=70.00",r.stdout)
    def test_missing_file_clean_error(self):
        r=self.run_script("validate_jobs_csv.py","/tmp/cnk-missing-file.csv"); self.assertEqual(r.returncode,1); self.assertNotIn("Traceback",r.stderr)
if __name__=="__main__": unittest.main()

sys.path.insert(0, str(ROOT / "scripts"))
from scarcity_score import scarcity_score

class TestScarcityScore(unittest.TestCase):
    def test_worked_example(self):
        r = scarcity_score(dict(employer_demand=4, repost_persistence=4, salary_pressure=3,
                                language_certification=4, supply_depth=3, location_constraint=2,
                                scope_specificity=3, competitor_intensity=3))
        self.assertEqual(r["score"], 67.0); self.assertEqual(r["band"], "Scarce")
        self.assertEqual(r["coverage_percent"], 100)
    def test_missing_renormalizes_not_zero(self):
        r = scarcity_score(dict(employer_demand=5))
        self.assertEqual(r["score"], 100.0); self.assertEqual(r["coverage_percent"], 15)
        self.assertEqual(r["evidence_coverage"], "weak")
    def test_rejects_out_of_range_and_unknown(self):
        with self.assertRaises(ValueError): scarcity_score(dict(employer_demand=6))
        with self.assertRaises(ValueError): scarcity_score(dict(nope=1))
