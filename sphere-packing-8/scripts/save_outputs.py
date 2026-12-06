"""Run each verification script and save its output in out/<name>.txt.

Each output file starts with the command, the date, the git commit, the script's sha256 and the Python version,
so a stale output can be detected without rerunning. The commit also covers the modules a script imports; the
sha256 covers only the script. Commit the scripts first: the header flags uncommitted changes to them.
gen_data.py is not run here; it writes ../site/data.js and checks nothing.
Run: cd scripts && python3 save_outputs.py [name.py ...]"""
import datetime, hashlib, os, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
CHECKS = ['series.py', 'numerics.py', 'lee_check.py', 'v52_sign.py', 'mero_check.py', 'weil_check.py', 'elliptic_check.py']


def git(*args):
    run = subprocess.run(['git', *args], cwd=HERE, capture_output=True, text=True)
    return run.stdout.strip() if run.returncode == 0 else None


commit = git('rev-parse', 'HEAD') or 'none (not a git checkout)'
if git('status', '--porcelain', '--', '*.py'):
    commit += ', with uncommitted changes to the scripts'
os.makedirs(os.path.join(HERE, 'out'), exist_ok=True)
for name in sys.argv[1:] or CHECKS:
    path = os.path.join(HERE, name)
    sha = hashlib.sha256(open(path, 'rb').read()).hexdigest()
    run = subprocess.run([sys.executable, name], cwd=HERE, capture_output=True, text=True)
    header = (f'# command: cd scripts && python3 {name}\n'
              f'# date: {datetime.datetime.now().astimezone().isoformat(timespec="seconds")}\n'
              f'# git commit: {commit}\n'
              f'# sha256({name}): {sha}\n'
              f'# python: {sys.version.split()[0]}\n'
              f'# exit status: {run.returncode}\n\n')
    with open(os.path.join(HERE, 'out', name[:-3] + '.txt'), 'w') as f:
        f.write(header + run.stdout + (('\n# stderr:\n' + run.stderr) if run.stderr else ''))
    print(f'{name}: exit {run.returncode}, {len(run.stdout.splitlines())} lines')
