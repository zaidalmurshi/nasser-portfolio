# siem-rule-checker

Simple detection rules on synthetic JSON logs from `siem-log-simulator`.

## Usage
python3 ../siem-log-simulator/simulator.py --count 30 --out sample.json
python3 checker.py sample.json
