import subprocess,sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
SCRIPT=ROOT/'src/generate_ballerina.py'
BOOK=ROOT/'templates/ballerina_pattern_calculator.xlsx'
def test_missing_choice_blocks(tmp_path):
    p=subprocess.run([sys.executable,str(SCRIPT),str(BOOK),str(tmp_path/'bad.pdf')],input='invalid\n',text=True,capture_output=True)
    assert p.returncode != 0
    assert not (tmp_path/'bad.pdf').exists()
def test_explicit_B2_generates(tmp_path):
    out=tmp_path/'test.pdf'
    p=subprocess.run([sys.executable,str(SCRIPT),str(BOOK),str(out),'--stitch','B2'],text=True,capture_output=True)
    assert p.returncode==0,p.stderr
    assert out.exists() and out.stat().st_size>1000
