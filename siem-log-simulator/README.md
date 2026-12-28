# siem-log-simulator

أداة خفيفة بلغة Python لتوليد سجلات أمنية مصطنعة (`synthetic JSON logs`) لاختبار قواعد الكشف وتحليل زمن الفرز في بيئات SIEM.

## التشغيل
```bash
python3 simulator.py --count 25 --out synthetic_events.json
