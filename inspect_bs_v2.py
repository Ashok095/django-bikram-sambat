import bikram_sambat
import inspect

print("bikram_sambat version:", getattr(bikram_sambat, '__version__', 'unknown'))

print("\n--- bikram_sambat.date attributes ---")
attrs = dir(bikram_sambat.date)
for a in attrs:
    if not a.startswith('__'):
        print(a)

print("\n--- bikram_sambat.datetime attributes ---")
attrs = dir(bikram_sambat.datetime)
for a in attrs:
    if not a.startswith('__'):
        print(a)

print("\n--- Testing Conversion ---")
try:
    d = bikram_sambat.date(2080, 1, 1)
    print(f"Created date: {d}")
    # Try to find any method that looks like conversion
    for method_name in dir(d):
        if 'ad' in method_name.lower() or 'convert' in method_name.lower():
            print(f"Potential conversion method: {method_name}")
except Exception as e:
    print(f"Error creating date: {e}")

# Check if there are standalone functions in the module
print("\n--- bikram_sambat module attributes ---")
for a in dir(bikram_sambat):
    if not a.startswith('__'):
        print(a)
