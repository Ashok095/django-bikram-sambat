import bikram_sambat
import inspect

print("bikram_sambat version:", getattr(bikram_sambat, '__version__', 'unknown'))
print("\n--- bikram_sambat.date attributes ---")
print(dir(bikram_sambat.date))

print("\n--- bikram_sambat.datetime attributes ---")
print(dir(bikram_sambat.datetime))

try:
    d = bikram_sambat.date(2080, 1, 1)
    print("\nSample date:", d)
    print("to_ad exists:", hasattr(d, 'to_ad'))
except Exception as e:
    print("Error creating date:", e)
