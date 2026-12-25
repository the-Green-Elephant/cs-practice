def parse_record(line: str) -> dict:
    fields = line.split(';')
    if len(fields) != 3:
        raise ValueError('В записи должно быть ровно три поля')

    city, temperature, date = (field.strip() for field in fields)
    if not city or not date:
        raise ValueError('Город и дата должны быть заполнены')

    try:
        temperature = float(temperature)
    except ValueError as error:
        raise ValueError('Температура должна быть числом') from error

    return {'city': city, 'temperature': temperature, 'date': date}


def read_valid(lines: list[str]) -> list[dict]:
    records = []
    for line in lines:
        if not line.strip():
            continue
        try:
            records.append(parse_record(line))
        except ValueError:
            continue
    return records
