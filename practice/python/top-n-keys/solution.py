def top_n_keys(data: dict, n: int) -> list:
    parts = sorted(data.items(), key=lambda x: x[1], reverse=True)[:n]

    result = []

    for key, value in parts:
        result.append(key)

    return result
