import sys

for line in sys.stdin:
    numbers = line.split()

    if len(numbers) == len(set(numbers)):
        print("is unique sequence")
    else:
        print("duplicate list")