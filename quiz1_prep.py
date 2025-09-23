
def mod(a, m, exp=1):
    # pow(73, 1, 13)) # where 1 is the exponent on a
    return pow(a, exp, m)


def modinv(a, m):
    # ax = 1 mod m    need to find the x that makes this equation true
    def egcd(a, b):
        if a == 0:
            return (b, 0, 1)
        else:
            g, y, x = egcd(b % a, a)
            return (g, x - (b // a) * y, y)
    
    g, x, _ = egcd(a, m)
    if g != 1:
        raise Exception("No modular inverse")
    return x % m


def mod_int_rings_add(m, a, b):
    return (a + b) % m 

def mod_int_rings_mul(m, a, b):
    return (a * b) % m




print(modinv(12, 31))  # 12^-1 = 13 mod 31

print(mod(7,13,5))  # 7**5 = 16807 = 11 mod 13

print(modinv(7, 11))  # 7^-1 = 8 mod 11

