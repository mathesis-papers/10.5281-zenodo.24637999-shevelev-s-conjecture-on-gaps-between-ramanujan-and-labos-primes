"""Finite examples of separation by a prime-free window."""

from itertools import accumulate
from math import isqrt


LIMIT = 200_000
RADII = (1, 4, 8, 12)


def sieve(limit):
    prime = bytearray(b"\x01") * (limit + 1)
    prime[:2] = b"\x00\x00"
    for divisor in range(2, isqrt(limit) + 1):
        if prime[divisor]:
            first = divisor * divisor
            prime[first::divisor] = bytes(1 + (limit - first) // divisor)
    return prime


def trial_prime(value):
    return value >= 2 and all(value % divisor for divisor in range(2, isqrt(value) + 1))


def check():
    prime = sieve(LIMIT)
    pi = list(accumulate(prime))
    count = [pi[value] - pi[value // 2] for value in range(LIMIT + 1)]
    first = {}
    for value, level in enumerate(count):
        first.setdefault(level, value)

    print(f"Exact integer sieve through {LIMIT}; trial division through each witness window.")
    print("radius prime left right F(left) n F(right) L_n lower_bound_on_R_n lower_bound_on_gap")
    for radius in RADII:
        for center_prime in range(radius + 1, (LIMIT - radius) // 2 + 1):
            left, right = 2 * center_prime - radius, 2 * center_prime + radius
            if prime[center_prime] and pi[right] == pi[left - 1]:
                break
        else:
            raise ValueError(f"No window for radius {radius}.")
        level = count[2 * center_prime - 1]
        first_hit = first[level]
        independent_primes = [value for value in range(2, right + 1) if trial_prime(value)]
        if independent_primes != [value for value in range(2, right + 1) if prime[value]]:
            raise ValueError(f"Sieve and trial division differ through {right}.")
        if not (count[left] >= level > count[right] and level > 0 and first_hit <= left):
            raise ValueError(f"Window at {center_prime} does not separate level {level}.")
        print(radius, center_prime, left, right, count[left], level, count[right],
              first_hit, right + 1, right + 1 - first_hit)
    print("The lower bounds follow from a finite dip; no exact R_n values are inferred.")


if __name__ == "__main__":
    check()
