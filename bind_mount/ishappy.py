def isHappy(n):
    """
    Return True if n is a happy number, and False if not.
    A happy number is defined by the following process:
    Starting with any positive integer, replace the number by the sum
    of the squares of its digits, and repeat the process until the number
    either equals 1 (happy) or loops endlessly in a cycle (not happy).
    """
    seen = set()
    while n != 1:
        if n in seen:
            return False
        seen.add(n)
        n = sum(int(d) ** 2 for d in str(n))
    return True

if __name__ == "__main__":
    sample0_output = isHappy(19)
    sample1_output = isHappy(2)

    with open("/app/bind_mount/output.txt", "w") as f:
        f.write(f"19: {sample0_output}\n")
        f.write(f"2: {sample1_output}\n")

    print("Results saved to /app/bind_mount/output.txt")
