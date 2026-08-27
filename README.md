# guest_greet — сторонний тул эксперимента ToolGuest

Референс-тул «стороннего автора» для эксперимента ToolGuest (аудит 04 §3).
Живёт в отдельном публичном git-репозитории (GitHub) и ставится на платформу
целиком через `tool install {source: <repo URL>}` — без docker-cp сидов.

Формат — стандарт `aq_tool_sdk/examples/README.md`:
manifest.json (entrypoint, схемы) + tool.py (stdin JSON → stdout JSON).

## Локальная проверка

```bash
echo '{"name":"Aq","style":"formal"}' | python3 tool.py
# {"greeting": "Dear Aq, we are pleased to welcome you to ToolGuest.", ...}
```

## Логика (не эхо)

- `style: friendly|formal` — выбор шаблона приветствия;
- `shout` — имя в верхнем регистре;
- `name_length`, `word_count` — аналитика имени;
- `style_used` — реально выбранный стиль (невалидный → friendly).
