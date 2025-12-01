# recursion.py
# IS211 Assignment 14
# Recursion: Fibonacci, GCD, and String Comparison

def fibonnaci(n):
    """
    Returns the nth Fibonacci number using recursion.
    (Function name matches the assignment requirement exactly.)
    """
    if n < 0:
        raise ValueError("n must be a non-negative integer")
    if n == 0:
        return 0
    if n == 1:
        return 1
    return fibonnaci(n - 1) + fibonnaci(n - 2)


# Optional alias to keep your original function name working too
def fibonacci(n):
    return fibonnaci(n)


def gcd(a, b):
    """
    Returns the greatest common divisor of a and b using Euclid's recursive algorithm.
    """
    if b == 0:
        return abs(a)
    return gcd(b, a % b)


def compareTo(s1, s2):
    """
    Recursively compares two strings.
    Returns:
        negative number if s1 < s2,
        0 if s1 == s2,
        positive number if s1 > s2
    """
    # Base cases
    if s1 == "" and s2 == "":
        return 0
    if s1 == "":
        return -1
    if s2 == "":
        return 1

    # Compare first characters
    if s1[0] != s2[0]:
        return ord(s1[0]) - ord(s2[0])

    # Recurse on the rest of the strings
    return compareTo(s1[1:], s2[1:])


# Test block (only runs if this file is executed directly)
if __name__ == "__main__":
    print("Fibonacci Tests:")
    for i in range(10):
        print(f"fibonnaci({i}) =", fibonnaci(i))

    print("\nGCD Tests:")
    print("gcd(48, 18) =", gcd(48, 18))
    print("gcd(101, 10) =", gcd(101, 10))

    print("\nString Comparison Tests:")
    print("compareTo('apple', 'banana') =", compareTo('apple', 'banana'))
    print("compareTo('hello', 'hello') =", compareTo('hello', 'hello'))
    print("compareTo('zoo', 'ant') =", compareTo('zoo', 'ant'))
