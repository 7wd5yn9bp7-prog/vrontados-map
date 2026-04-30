import sys

with open('index.html', 'r', encoding='utf-8') as f:
    content = f.read()

if 'innerHTML =' in content:
    print("WARNING: innerHTML still exists in file.")
    sys.exit(1)

print("innerHTML successfully removed.")
