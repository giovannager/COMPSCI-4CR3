# ========================================
# Stream Cipher / LFSR Utilities
# ========================================

from typing import List, Tuple
import numpy as np

# -----------------------
# XOR encryption/decryption
# -----------------------
def xor_bits(msg: List[int], keystream: List[int]) -> List[int]:
    """Encrypt/decrypt a message with XOR given keystream bits"""
    return [(m ^ k) for m, k in zip(msg,keystream)]

# -----------------------
# Linear Congruential Generator (LCG)
# -----------------------
def solve_lcg(states: List[int], m: int) -> Tuple[int, int]:
    """
    Solve for parameters (a, b) of an LCG:
        s_{i+1} ≡ a*s_i + b (mod m)
    given at least 3 consecutive states.
    """
    s1, s2, s3 = states[0], states[1], states[2]
    # Equation system:
    # s2 ≡ a*s1 + b mod m
    # s3 ≡ a*s2 + b mod m
    # Solve for a, b
    num = (s3 - s2) % m
    den = (s2 - s1) % m
    # find modular inverse of den mod m
    def modinv(x, m):
        # extended Euclidean algorithm
        a0, a1, m0, m1 = 1, 0, 0, 1
        r0, r1 = m, x
        while r1:
            q = r0 // r1
            r0, r1, a0, a1, m0, m1 = (
                r1,
                r0 - q * r1,
                m0 - q * a0,
                m1 - q * a1,
                a0,
                a1,
            )
        if r0 != 1:
            raise ValueError("No inverse exists")
        return m0 % m
    a = (num * modinv(den, m)) % m
    b = (s2 - a * s1) % m
    return a, b

# -----------------------
# LFSR simulation
# -----------------------
def lfsr_sequence(coeffs: List[int], state: List[int], n: int) -> List[int]:
    """
    Generate n output bits from an LFSR.

    coeffs: [p_{m-1}, ..., p1, p0]  (descending powers, polynomial form)
            Example: x^3 + x + 1 -> [0,1,1]
    state : [s_{m-1}, ..., s0] initial register state
    Returns: n output bits
    """
    m = len(coeffs)
    reg = state.copy()
    seq = []

    for _ in range(n):
        # Output = rightmost bit
        seq.append(reg[-1])
        # Feedback = XOR of tapped bits
        feedback = 0
        for j, c in enumerate(coeffs):
            if c == 1:
                feedback ^= reg[-(j+1)]  # tap s_j
        # Shift right
        reg = [feedback] + reg[:-1]
    return seq


def lfsr_period(coeffs: List[int], state: List[int]) -> int:
    m = len(coeffs)
    reg = state.copy()
    seen = {}
    idx = 0
    while True:
        tup = tuple(reg)
        if tup in seen:
            return idx - seen[tup]
        seen[tup] = idx
        # Advance one step
        feedback = 0
        for j, c in enumerate(coeffs):
            if c == 1:
                feedback ^= reg[-(j+1)]
        reg = [feedback] + reg[:-1]
        idx += 1


# Message bits and keystream bits
msg       = [1, 0, 1, 1, 0, 1]
keystream = [0, 1, 0, 1, 1, 0]

cipher = xor_bits(msg, keystream)
print("Ciphertext:", cipher)          # [1, 1, 1, 0, 1, 1]

# XOR again with same keystream to decrypt
plain = xor_bits(cipher, keystream)
print("Recovered plaintext:", plain)  # [1, 0, 1, 1, 0, 1] (matches original)
print()


# Suppose LCG: s_{i+1} = 5*s_i + 3 mod 16
m = 16
a, b = 5, 3
s0 = 7
states = [(a*s0 + b) % m, (a*((a*s0+b)%m)+b) % m, 0]  # fill with first 2 states

# Actually compute 3 consecutive states
s1 = (a*s0 + b) % m
s2 = (a*s1 + b) % m
s3 = (a*s2 + b) % m
states = [s1, s2, s3]
print("Observed states:", states)  # e.g. [6, 1, 8]

# Solve for a,b
sol_a, sol_b = solve_lcg(states, m)
print("Recovered parameters:", sol_a, sol_b)  # should be (5,3)
print()


# Example: Fibonacci LFSR with feedback x^3 + x + 1 
coeffs = [1,1,0]   # x^3 + x + 1
state  = [1,0,0]   # initial state [s2,s1,s0]
print("Seq:", lfsr_sequence(coeffs, state, 21))
print("Period:", lfsr_period(coeffs, state))  # Expected: 7
print()

coeffs = [1,1,0,0]  # x^4 + x + 1
state  = [1,0,0,0]
print("Seq:", lfsr_sequence(coeffs, state, 15))
print("Period:", lfsr_period(coeffs, state))  # Expected: 15