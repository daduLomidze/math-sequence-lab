
def arithmetic_nth_term(a1, d, n):
    if n<=0:
        raise ValueError("n must be a positive integer")
    return a1 + (n-1)*d

def geometric_nth_term(b1, r, n):
    if n<=0:
        raise ValueError("n must be a positive integer")
    return b1*r**(n-1)

if __name__ == "__main__":
    print(arithmetic_nth_term(2, 3, 1)) 
    print(arithmetic_nth_term(2, 3, 5)) 
    print(geometric_nth_term(2, 3, 4))
