import math
import time

# ------------------------------------------------------------
# Generate primes up to 'limit' using the Sieve of Eratosthenes.
# Returns a tuple (primes_list, write_operations_count).
# ------------------------------------------------------------
def sieve_primes(limit):
    checks = 0
    # Boolean array: True means "potentially prime"
    sieve = [True] * (limit + 1)
    #0 and 1 are not prime
    sieve[0:2] = [False, False]
    
    # Mark off multiples of each prime starting at 2
    for p in range(2, int(math.sqrt(limit)) + 1):
        if sieve[p]:
            # Cross out every multiple of p
            for multiple in range(p * p, limit + 1, p):
                checks += 1
                sieve[multiple] = False
                
    # Collect all indices still marked True
    primes = [i for i, is_prime in enumerate(sieve) if is_prime]
    return primes, checks

# ------------------------------------------------------------
# Naively check whether a single number 'n' is prime.
# Returns True if prime, False otherwise.
# ------------------------------------------------------------
def is_prime_naive(n):
    if n < 2:
        return False
    # Try dividing by every integer up to sqrt(n)
    for i in range(2, int(math.sqrt(n)) + 1):
        if n % i == 0:
            return False
    return True

# ------------------------------------------------------------
# Generate primes up to 'limit' by applying naive primality test
# to each candidate. Returns (primes_list, division_checks_count).
# ------------------------------------------------------------
def naive_list_primes(limit):
    checks = 0
    primes = []
    
    for num in range(2, limit + 1):
        for i in range(2, int(math.sqrt(num)) + 1):
            checks += 1
            if num % i == 0:
                break
        else:
            # No divisor found → num is prime.
            primes.append(num)
        return primes, checks
    
# ------------------------------------------------------------
# Factorise 'n' into its prime factors.
# Returns (factors_list, division_checks_count).
# ------------------------------------------------------------
def prime_factors(n):
    factors = []
    checks = 0
    while n % 2 == 0:
        factors.append(2)
        n //= 2
        checks += 1
    for i in range(3, int(math.sqrt(n)) + 1, 2):
        while n % i == 0:
            factors.append(i)
            n //= i
            checks += 1
        if n > 1:
            factors.append(n)
        return factors, checks

# ------------------------------------------------------------
# Compare sieve vs. naive methods up to 'limit'.
# Prints count of primes, check/write operations, and timings.
# ------------------------------------------------------------
def compare(limit):
    print(f"\nComparing prime generation up to {limit}\n")
    start = time.perf_counter()
    sieve_list, sieve_checks = sieve_primes(limit)
    sieve_time = time.perf_counter() - start
    
    start = time.perf_counter()
    naive_list, naive_checks = naive_list_primes(limit)
    naive_time = time.perf_counter() - start
    
    print(f"Sieve: {len(sieve_list)} primes, {sieve_checks} writes, {sieve_time:.4f}s")
    print(f"Naive: {len(naive_list)} primes, {naive_checks} checks, {naive_time:.4f}s")
    
# ------------------------------------------------------------
# Helper: prompt until user enters a valid integer ≥ min_value.
# ------------------------------------------------------------
def get_valid_int(prompt, min_value = 2):
    while True:
        try:
            value = int(input(prompt))
        except ValueError:
            print("Invalid input. Please enter an integer.")
            continue
        if value < min_value:
            print(f"Please enter an integer ≥ {min_value}.")
            continue
        return value

# ------------------------------------------------------------
# Interactive CLI menu with input validation.
# ------------------------------------------------------------
def main():
    while True:
        print("\nPrime Toolkit")
        print("1. List primes with Sieve")
        print("2. List primes naively")
        print("3. Factorise a number")
        print("4. Compare methods")
        print("5. Exit")
        choice = input("Choose (1 - 5): ")
        
        if choice == "1":
            n = get_valid_int("Limit (≥ 2): ")
            primes, checks = sieve_primes(n)
            print(f"Primes up to {n} ({len(primes)}): {primes}")
            print(f"Wrote to array {checks} times.")
            
        elif choice == "2":
            n = get_valid_int("Limit (≥ 2): ")
            primes, checks = naive_list_primes(n)
            print(f"Primes up to {n} ({len(primes)}): {primes}")
            print(f"Performed {checks} divisibility checks.")
            
        elif choice == "3":
            x = get_valid_int("Number to factorise (≥ 2): ")
            factors, checks = prime_factors(x)
            print(f"Prime factors of {x}: {factors}")
            print(f"Performed {checks} division checks.")
            
        elif choice == "4":
            limit = get_valid_int("Compare up to (≥ 2): ")
            compare(limit)
            
        elif choice == "5":
            print("Goodbye!")
            break
        
        else:
            print("Invalid choice. Try again.")
            
if __name__ == "__main__":
    main()