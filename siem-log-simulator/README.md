# siem-log-simulator

أداة خفيفة بلغة Python لتوليد سجلات أمنية مصطنعة (`synthetic JSON logs`) لاختبار قواعد الكشف، ومحاكاة ضوضاء التنبيهات، وتقييم زمن الفرز في بيئات SIEM.

## أنواع الأحداث المولّدة
- `auth_failed`: محاولات دخول فاشلة متكررة (Brute-force / Credential Stuffing).
- `port_scan`: مسح منافذ متسلسل على نطاق داخلي وهمي.
- `web_anomaly`: طلبات شاذة أو مسارات غير معتادة على خادم ويب.
- `privilege_escalation`: محاولة رفع صلاحيات تستدعي فرزاً عاجلاً.

## التشغيل
```bash
python3 simulator.py --count 25 --out synthetic_events.json
