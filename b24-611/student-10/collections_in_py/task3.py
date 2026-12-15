error_codes = [101, 205, 101, 404, 205, 101]
counts = {}

for code in error_codes:
    if code in counts:
        counts[code] = counts[code] + 1
    else:
        counts[code] = 1

print(counts)

