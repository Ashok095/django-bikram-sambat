import bikram_sambat
try:
    dt = bikram_sambat.datetime.from_str('2080-01-01T10:00:00')
    print(f"Parsed with T: {dt}")
except ValueError as e:
    print(f"Failed with T: {e}")

try:
    dt = bikram_sambat.datetime.from_str('2080-01-01 10:00:00')
    print(f"Parsed with space: {dt}")
except ValueError as e:
    print(f"Failed with space: {e}")
