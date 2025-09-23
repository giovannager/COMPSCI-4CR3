from typing import List, Tuple, Dict
import numpy as np

ALPHABET = "abcdefghijklmnopqrstuvwxyz"
M = 26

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



ct = "MDMZ GFMZAMZQMV QV AMKZMB KWLMU LMWVBABZMABM BPM MAAUMKM WN NZMYYCVMG IZTMQAQA. MDMZ TMBBMZ MVBZMZM QV BPM UMUUIOM PMTXA LMUMKB BPM PQLLMV XI BBMZVA."

al = "EVER YXERSERIEN IN SECRET CODEM DEONTSTRESTE THE ESSMECE OF FREQQUNEY ARLEISIS. EVER LETTER ENTRERE IN THE MEMMAGE HELPS DEMECT THE HIDDEN PA TTERNS.  "


hp = "EVERY EXPERIENCE IN SECRET CODE DEMONSTRATES THE ESSENCE OF FREQUENCY ANALYSIS. EVERY LETTER ENTERED IN THE MESSAGE HELPS DETECT THE HIDDEN PATTERNS."

almost2 = "EVER "

print(caesar_decrypt(ct, 8))

# for i in range(26):
#     print(caesar_decrypt(ct, i))
#     print()