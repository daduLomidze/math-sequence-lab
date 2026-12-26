
def nth_term(a1, d, n):
    if n<=0:
        raise ValueError("n must be a positive integer")
    return a1 + (n-1)*d

if __name__ == "__main__":
    print(nth_term(2, 3, 1)) # 2
    print(nth_term(2, 3, 5)) # 14
