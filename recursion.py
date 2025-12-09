def fibonnaci(n):
    if n <= 1:
        return n
    
    else:
        return fibonnaci(n - 1) + fibonnaci(n - 2)


def gcd(a, b):
    if b == 0:
        return a

    else:
        return gcd(b, a % b)


def compareTo(s1, s2):
    if len(s1) == 0 and len(s2) == 0:
        return 0

    if len(s1) == 0:
        return -1

    if len(s2) == 0:
        return 1

    if s1[0] < s2[0]:
        return -1
    elif s1[0] > s2[0]:
        return 1
    
    else:
        return compareTo(s1[1:], s2[1:])


def main():
    print("--- Fibonacci Test ---")
    print("Fibonacci(0) should be 0:", fibonnaci(0))
    print("Fibonacci(1) should be 1:", fibonnaci(1))
    print("Fibonacci(6) should be 8:", fibonnaci(6))

    print("\n--- GCD Test ---")
    print("GCD of 10 and 0 should be 10:", gcd(10, 0))
    print("GCD of 48 and 18 should be 6:", gcd(48, 18))
    
    print("\n--- String Comparison Test ---")
    print("'word' vs 'word':", compareTo('word', 'word'))
    print("'document' vs 'word':", compareTo('document', 'word'))
    print("'pebble' vs 'beat':", compareTo('pebble', 'beat'))


if __name__ == "__main__":
    main()