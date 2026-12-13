import json
from pathlib import Path

from bot import reply

scenarios = json.loads((Path(__file__).parent / "tests" / "scenarios.json").read_text(encoding="utf-8"))

passed = 0
for s in scenarios:
    answer = reply(s["message"])
    low = answer.lower()
    missing = [w for w in s["must_contain"] if w.lower() not in low]
    forbidden = [w for w in s["must_not_contain"] if w.lower() in low]
    if not missing and not forbidden:
        passed += 1
        print(f"OK    {s['id']}. {s['name']}")
    else:
        print(f"ОШИБКА {s['id']}. {s['name']}")
        print(f"      Ответ бота: {answer}")
        if missing:
            print(f"      Не хватает: {missing}")
        if forbidden:
            print(f"      Лишнее: {forbidden}")

print(f"\nПройдено: {passed} из {len(scenarios)}")
