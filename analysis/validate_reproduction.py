"""Execute independent tests and verify deterministic outputs plus input preservation."""
import hashlib
import json
from pathlib import Path
import subprocess
import sys

ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'results/full_analysis'


def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()


def main():
    audit=json.loads((OUT/'input_audit.json').read_text())
    before={p.name:sha(p) for p in OUT.iterdir() if p.is_file()}
    test=subprocess.run([sys.executable,str(ROOT/'analysis/test_analysis.py')],cwd=ROOT,capture_output=True,text=True)
    if test.returncode:
        print(test.stdout+test.stderr);raise SystemExit(test.returncode)
    rerun=subprocess.run([sys.executable,str(ROOT/'analysis/analyze_experiment.py')],cwd=ROOT,capture_output=True,text=True)
    if rerun.returncode:
        print(rerun.stdout+rerun.stderr);raise SystemExit(rerun.returncode)
    after={p.name:sha(p) for p in OUT.iterdir() if p.is_file()}
    assert before==after,'Analysis outputs changed on identical-input reproduction'
    assert all(sha(ROOT/f)==h for f,h in audit['input_sha256'].items()),'Frozen input changed'
    tests_ran=next((l for l in test.stderr.splitlines() if l.startswith('Ran ')),None)
    result=dict(status='passed',independent_test_summary=tests_ran,independent_test_log=test.stderr,
                deterministic_output_files=len(after),all_outputs_byte_identical=True,frozen_inputs_unchanged=True,
                analysis_script_sha256=sha(ROOT/'analysis/analyze_experiment.py'),
                test_script_sha256=sha(ROOT/'analysis/test_analysis.py'),
                human_annotation='pending; blank templates only',external_preregistration='not established')
    (ROOT/'results/full_analysis_validation.json').write_text(json.dumps(result,indent=2)+'\n')
    print(tests_ran);print(f'{len(after)} outputs reproduced byte-identically; all frozen inputs unchanged.')


if __name__=='__main__':main()
