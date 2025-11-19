import bikram_sambat
try:
    dt = bikram_sambat.datetime.strptime('2080-01-01 10:00:00', '%Y-%m-%d %H:%M:%S')
    print(f"Parsed with strptime space: {dt}")
except Exception as e:
    print(f"Failed with strptime space: {e}")

try:
    dt = bikram_sambat.datetime.strptime('2080-01-01T10:00:00', '%Y-%m-%dT%H:%M:%S')
    print(f"Parsed with strptime T: {dt}")
except Exception as e:
    print(f"Failed with strptime T: {e}")
