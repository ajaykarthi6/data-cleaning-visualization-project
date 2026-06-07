"""Run all scripts in order."""
import subprocess, sys, os

scripts = ['01_data_cleaning.py', '02_visualization.py', '03_report.py']
base = os.path.dirname(__file__)

for s in scripts:
    print(f"\n{'─'*50}\nRunning {s}...\n{'─'*50}")
    result = subprocess.run([sys.executable, os.path.join(base, s)], capture_output=False)
    if result.returncode != 0:
        print(f"❌ {s} failed"); sys.exit(1)
print("\n🎉 All scripts completed successfully!")
