# RSA 

A simple implementation of RSA in Python for learning the stuff. This project walks through the core RSA steps:
- Key generation (choose primes, compute modulus and totient, select public exponent, compute private exponent)
- Encryption
- Decryption

## The steps include

- **RSA key generation**
  - Generate primes `p` and `q`
  - Compute `n = p * q`
  - Compute Euler’s totient `φ(n) = (p - 1) * (q - 1)`
  - Choose public exponent `e` such that `gcd(e, φ(n)) = 1`
  - Compute private exponent `d` as the modular inverse of `e` modulo `φ(n)`

- **Encryption**
  - Convert plaintext bytes (or integers) into an integer message `m`
  - Compute ciphertext `c = m^e mod n`

- **Decryption**
  - Compute plaintext `m = c^d mod n`
  - Convert integer message back into bytes (if applicable)


