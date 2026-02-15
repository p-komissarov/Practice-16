def get_primes() -> set[int]:
    """
    Finds all prime numbers less than n using the Sieve of Eratosthenes algorithm 
    implemented with sets.
    
    Returns:
        set[int]: A set of prime numbers smaller than the given input n.
    """
    input_str = input("Enter a natural number n: ").strip()
    if not input_str:
        return set()
        
    n = int(input_str)
    if n < 2:
        return set()

    primes = set(range(2, n))
    
    for i in range(2, int(n**0.5) + 1):
        if i in primes:
            multiples = set(range(i * i, n, i))
            primes -= multiples
            
    return primes


if __name__ == "__main__":
    result = get_primes()
    sorted_primes = sorted(list(result))
    print(f"Prime numbers: {sorted_primes}")