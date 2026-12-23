def parse_event(line: str) -> dict:
	parts = line.split(maxsplit=2)
	if len(parts) != 3:
		raise ValueError("Некорректная строка")

	time, level, message = parts

	if level not in {"DEBUG", "INFO", "WARNING", "ERROR"}:
		raise ValueError("Неизвестный уровень")

	if not message.strip():
		raise ValueError("Пустое сообщение")

	return {"time": time, "level": level, "message": message}

def count_levels(lines) -> dict:
	counts = {}

	for line in lines:
		if not line.strip():
			continue

		try:
			event = parse_event(line)
			level = event["level"]
			counts[level] = counts.get(level, 0) + 1
		except ValueError:
			counts["BROKEN"] = counts.get("BROKEN", 0) + 1
	return counts