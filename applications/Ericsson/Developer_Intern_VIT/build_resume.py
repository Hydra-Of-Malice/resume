"""Compile the Ericsson resume and cover letter with XeLaTeX (build files stay in ignored build/).

Usage: python build_resume.py
"""
from pathlib import Path
import shutil
import subprocess

ROOT = Path(__file__).resolve().parent
NAMES = ['Aditya_Arnav_Ericsson', 'Aditya_Arnav_Ericsson_Cover_Letter']

def build():
    engine = shutil.which('xelatex')
    if not engine:
        raise SystemExit('XeLaTeX is required. Install MiKTeX or TeX Live.')
    build_dir = ROOT / 'build'
    build_dir.mkdir(exist_ok=True)
    for name in NAMES:
        command = [engine, '-no-shell-escape', '-interaction=nonstopmode',
                   '-halt-on-error', '-output-directory=build', name + '.tex']
        for _ in range(2):
            result = subprocess.run(command, cwd=ROOT, capture_output=True, text=True)
            if result.returncode:
                raise SystemExit(result.stdout + result.stderr)
        log = (build_dir / (name + '.log')).read_text(encoding='utf-8', errors='replace')
        if 'Overfull \hbox' in log or 'Overfull \vbox' in log:
            raise SystemExit('Layout overflow in ' + name)
        shutil.copyfile(build_dir / (name + '.pdf'), ROOT / (name + '.pdf'))
        print(ROOT / (name + '.pdf'))

if __name__ == '__main__':
    build()
