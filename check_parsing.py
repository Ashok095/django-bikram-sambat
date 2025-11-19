import bikram_sambat

print("Checking parsing methods...")

try:
    print("bikram_sambat.date.from_str:", hasattr(bikram_sambat.date, 'from_str'))
except:
    print("bikram_sambat.date.from_str: Error accessing")

try:
    print("bikram_sambat.datetime.from_str:", hasattr(bikram_sambat.datetime, 'from_str'))
except:
    print("bikram_sambat.datetime.from_str: Error accessing")

# Try parsing with isoformat
try:
    d = bikram_sambat.date.fromisoformat("2080-01-01")
    print(f"fromisoformat('2080-01-01') works: {d}")
except Exception as e:
    print(f"fromisoformat failed: {e}")

# Try strptime on datetime
try:
    dt = bikram_sambat.datetime.strptime("2080-01-01", "%Y-%m-%d")
    print(f"datetime.strptime works: {dt}")
    print(f"datetime.strptime(...).date(): {dt.date()}")
except Exception as e:
    print(f"datetime.strptime failed: {e}")
