import random
import math

def isPrime(num):
    if(num < 2):
        return False
    for i in range(2, int(math.sqrt(num)) + 1):
        if(num % i == 0):
            return False
    return True

def generatePrimeNumber(min, max):
    prime = random.randint(min, max)
    while(not isPrime(prime)):
        prime = random.randint(min, max)
    return prime

def mod_inverse(e, phi):
    for x in range(3, phi):
        if((e * x) % phi == 1):
            return x


p, q = generatePrimeNumber(1000, 5000), generatePrimeNumber(1000, 5000)
while(p == q):
    q = generatePrimeNumber(1000, 5000)

n = p * q
phi_n = (p - 1) * (q - 1)

e = random.randint(3, phi_n - 1)

while(math.gcd(e, phi_n) != 1):
    e = random.randint(3, phi_n - 1)

d = mod_inverse(e, phi_n)

print("Public Key: (", e, ",", n, ")")
print("Private Key: (", d, ",", n, ")")

# enter message
# message = input("Enter the message to encrypt: ")

with open("encrypt.txt", "r") as file:
    message = file.read()

#encrypt the text
message_asc = [ord(char) for char in message]
cipher  =[pow(m, e, n) for m in message_asc]
print("Cipher Text: ", cipher)

#decrypt the text
message_decoded = [pow(c, d, n) for c in cipher]
message_rec = "".join(chr(m) for m in message_decoded)
print("Decrypted message:", message_rec)

# store it back to file
with open("decrypt.txt", "w") as file:
    file.write(message_rec)