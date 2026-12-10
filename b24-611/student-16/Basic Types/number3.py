def count_error(error_codes: list[int]) -> dict[int, int]:
    error_count = {}

    for code in error_codes:
        if code in error_count:
            error_count[code] = error_count[code] + 1
        else:
            error_count[code] = 1
    return error_count

error_codes = [101, 205, 101, 404, 205, 101]
error_counts = count_error(error_codes)

print(error_counts)
