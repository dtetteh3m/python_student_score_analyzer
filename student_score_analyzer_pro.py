def calculate_average(scores):
    return sum(scores) / len(scores) if scores else 0

def highest_score(scores):
    return max(scores) if scores else None

def lowest_score(scores):
    return min(scores) if scores else None

def count_above_average(scores):
    if not scores:
        return 0
    avg = calculate_average(scores)
    return sum(1 for s in scores if s > avg)

# --- input collection ---
while True:
    try:
        n = int(input("How many students are there in the class: "))
        if n < 0:
            print("Please enter 0 or a positive number.")
            continue
        break
    except ValueError:
        print("Please enter a valid integer.")

scores = []
for i in range(1, n + 1):
    while True:
        try:
            s = int(input(f"Please enter student {i} score: "))
            if s < 0:
                print("Score cannot be negative. Try again.")
                continue
            scores.append(s)
            break
        except ValueError:
            print("Please enter a valid integer score.")

# --- reporting ---
avg = calculate_average(scores)
hi = highest_score(scores)
lo = lowest_score(scores)
above = count_above_average(scores)

print(f"Average student score: {avg:.2f}")
print(f"Highest student score: {hi if hi is not None else 'N/A'}")
print(f"Lowest student score: {lo if lo is not None else 'N/A'}")
print(f"Students above average: {above}")
