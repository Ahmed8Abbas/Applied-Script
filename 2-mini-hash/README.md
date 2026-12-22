# Övning 2 – MD5 Hash Cracker med Hashcat

## Password Policy & Rainbow Tables
* **Gräns för CrackStation (Rainbow Tables):** Vid **10 siffror** (`10^10`) slutar CrackStation att kunna slå upp numeriska MD5-hashar direkt.
* **Längdens påverkan:** Ju längre lösenordet är, desto större blir nyckelrymden (`10^N`), vilket gör det omöjligt att förberäkna och lagra alla kombinationer i en rainbow table.
* **Vald Password Policy:** **11 siffror (`[0-9]`, mask: `?d?d?d?d?d?d?d?d?d?d?d`)** genererade med Python-modulen `secrets`.

## Användning
```bash
# Generera 10 MD5-hashar
./safe-hash.py > my_passwords.txt

# Knäck hashar med Hashcat
./crack-hash.sh my_passwords.txt ?d?d?d?d?d?d?d?d?d?d?d
```

## Pwned-bevis (Labbpartner)

All 10 password hashes cracked using Hashcat!

![Pwned](pwned.png)
