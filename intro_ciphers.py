
"""
crypto_utils.py

Utilities for basic classical ciphers used in your course:
- modular inverse (extended Euclid)
- Caesar (shift) cipher encrypt/decrypt + brute force
- Affine cipher encrypt/decrypt + brute force
- Substitution encryption (apply mapping)
- Simple English scoring to help choose likely plaintexts when bruteforcing

Save as crypto_utils.py and run: python crypto_utils.py
"""

from typing import Dict, Tuple, List

ALPHABET = "abcdefghijklmnopqrstuvwxyz"
M = 26

# ---------------------------
# Math helpers
# ---------------------------
def egcd(a: int, b: int) -> Tuple[int,int,int]:
    """Extended Euclidean Algorithm: returns (g, x, y) such that ax + by = g = gcd(a,b)"""
    if a == 0:
        return (b, 0, 1)
    else:
        g, y, x = egcd(b % a, a)
        return (g, x - (b // a) * y, y)

def modinv(a: int, m: int) -> int:
    """Modular inverse of a mod m. Raises ValueError if inverse does not exist."""
    g, x, _ = egcd(a, m)
    if g != 1:
        raise ValueError(f"No modular inverse for {a} mod {m} (gcd={g})")
    return x % m

# ---------------------------
# Caesar cipher
# ---------------------------
def caesar_encrypt(plaintext: str, k: int) -> str:
    out = []
    for ch in plaintext:
        if ch.isalpha():
            is_upper = ch.isupper()
            idx = ALPHABET.index(ch.lower())
            new = ALPHABET[(idx + k) % M]
            out.append(new.upper() if is_upper else new)
        else:
            out.append(ch)
    return "".join(out)

def caesar_decrypt(ciphertext: str, k: int) -> str:
    return caesar_encrypt(ciphertext, (-k) % M)

def caesar_bruteforce(ciphertext: str) -> List[Tuple[int,str]]:
    results = []
    for k in range(M):
        pt = caesar_decrypt(ciphertext, k)
        results.append((k, pt))
    return results

# ---------------------------
# Affine cipher
# ---------------------------
def affine_encrypt(plaintext: str, a: int, b: int) -> str:
    # a must be invertible mod 26
    out = []
    for ch in plaintext:
        if ch.isalpha():
            is_upper = ch.isupper()
            idx = ALPHABET.index(ch.lower())
            y = (a * idx + b) % M
            out.append(ALPHABET[y].upper() if is_upper else ALPHABET[y])
        else:
            out.append(ch)
    return "".join(out)

def affine_decrypt(ciphertext: str, a: int, b: int) -> str:
    a_inv = modinv(a, M)
    out = []
    for ch in ciphertext:
        if ch.isalpha():
            is_upper = ch.isupper()
            y = ALPHABET.index(ch.lower())
            x = (a_inv * (y - b)) % M
            out.append(ALPHABET[x].upper() if is_upper else ALPHABET[x])
        else:
            out.append(ch)
    return "".join(out)

def affine_bruteforce(ciphertext: str) -> List[Tuple[Tuple[int,int], str]]:
    candidates = []
    valid_a = [a for a in range(1, M) if egcd(a, M)[0] == 1]
    for a in valid_a:
        for b in range(M):
            try:
                pt = affine_decrypt(ciphertext, a, b)
                candidates.append(((a,b), pt))
            except ValueError:
                continue
    return candidates

# ---------------------------
# Substitution cipher (apply mapping)
# ---------------------------
def substitution_encrypt(plaintext: str, mapping: Dict[str,str]) -> str:
    out = []
    for ch in plaintext:
        if ch.isalpha():
            is_upper = ch.isupper()
            key = ch.lower()
            mapped = mapping.get(key, '?')  # unknown mapping -> '?'
            out.append(mapped.upper() if is_upper else mapped)
        else:
            out.append(ch)
    return "".join(out)

# ---------------------------
# Small English scoring heuristic (very lightweight)
# ---------------------------
COMMON_WORDS = [
    "the","be","to","of","and","a","in","that","have","i","we","you","is",
    "attack","meet","library","noon"
]

def english_score(text: str) -> int:
    t = text.lower()
    score = 0
    for w in COMMON_WORDS:
        if w in t:
            score += 1
    # reward spaces and vowel frequency as a weak heuristic
    score += t.count(' ')
    score += sum(t.count(v) for v in "aeiou") // 10
    return score

# ---------------------------
# Demo / CLI (small examples)
# ---------------------------
def demo():
    print("=== Demo: modular and cipher helpers ===\n")
    print("73 mod 13 =", 73 % 13)
    print("5^-1 mod 9 =", modinv(5,9))
    print("7^5 mod 13 =", pow(7,5,13))
    print()

    # Caesar examples
    print("Caesar encrypt 'attack' k=17 ->", caesar_encrypt("attack", 17))
    ct = "rkkrtb"
    print("Caesar decrypt '{}' k=17 -> {}".format(ct, caesar_decrypt(ct, 17)))

    # Show Caesar bruteforce top candidates (by english_score)
    cf = caesar_bruteforce(ct)
    scored_cf = sorted([(k,pt,english_score(pt)) for k,pt in cf], key=lambda x: -x[2])
    print("\nTop Caesar brute-force candidates (heuristic):")
    for k, pt, score in scored_cf[:6]:
        print(f" k={k:2d} | score={score:2d} | {pt}")

    # Affine examples
    print("\nAffine encrypt 'attack' (a=5,b=8) ->", affine_encrypt("attack", 9, 13))
    print("Affine decrypt 'nccnfz' (a=9,b=2) ->", affine_decrypt("nccnfz", 9, 13))

    # Affine brute force (show a few scored)
    afc = affine_bruteforce("ZEBBW")
    scored_af = sorted([(a_b,pt,english_score(pt)) for a_b,pt in afc], key=lambda x: -x[2])
    print("\nTop Affine brute-force candidates (heuristic):")
    for (a,b), pt, score in scored_af[:8]:
        print(f" a={a:2d}, b={b:2d} | score={score:2d} | {pt}")

    # Substitution sample mapping and example
    sample_mapping = {'a':'q','b':'w','c':'e','d':'r','e':'t','f':'y','g':'u','h':'i','i':'o','j':'p',
                      'k':'a','l':'s','m':'d','n':'f','o':'g','p':'h','q':'j','r':'k','s':'l','t':'z',
                      'u':'x','v':'c','w':'v','x':'b','y':'n','z':'m'}
    print("\nSample substitution encrypt 'hello' ->", substitution_encrypt("hello", sample_mapping))
    print("\nDemo complete. Use the functions in this file to encrypt/decrypt or brute-force.\n")

# ---------------------------
# If run as script, run demo
# ---------------------------
if __name__ == "__main__":
    demo()


