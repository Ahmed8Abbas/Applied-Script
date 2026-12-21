import platform
import hashlib
import time

# 1. Kontroll av operativsystem
system = platform.system()

if system == "Windows":
    print("[*] Windows upptäckt. Scriptet fortsätter...")
elif system == "Linux":
    print("[!] Linux upptäckt. Detta script är avsett för Windows.")
    exit()
elif system == "Darwin":
    print("[!] macOS upptäckt. Detta script är avsett för Windows.")
    exit()
else:
    print(f"[!] Okänt operativsystem ({system}). Avbryter körning.")
    exit()

# 2. Definiera EICAR-strängen och skapa VirusTotal-länk
eicar_str = r"X5O!P%@AP[4\PZX54(P^)7CC)7}$EICAR-STANDARD-ANTIVIRUS-TEST-FILE!$H+H*"
sha256_hash = hashlib.sha256(eicar_str.encode("utf-8")).hexdigest()
print(f"[*] EICAR SHA-256 : {sha256_hash}")
print(f"[*] VirusTotal    : https://virustotal.com{sha256_hash}")

# 3. Skapa EICAR-testfilen
filnamn = "AV-TEST-NOT-DANGEROUS.txt"
print(f"[*] Skapar testfil: {filnamn}...")

try:
    with open(filnamn, "w", encoding="utf-8") as f:
        f.write(eicar_str)
except Exception as e:
    print(f"[!] Kunde inte skapa filen (redan blockerad av AV): {e}")

# 4. Vänta 3 sekunder på AV/EDR-respons
print("[*] Väntar 3 sekunder på att AV/EDR ska analysera filen...")
time.sleep(3)

# 5. Kontrollera om filen finns kvar eller tagits bort
try:
    with open(filnamn, "r", encoding="utf-8") as f:
        fil_innehall = f.read()

    if fil_innehall == eicar_str:
        print("[!] VARNING: Filen finns fortfarande kvar och kunde läsas!")
except Exception as e:
    print("[!!!] Filen kunde inte läsas!")
    print("[!!!] AV har tagit bort/karantänat filen.")
    print("[---] Din AV/EDR-lösning är helt fungerande och skyddar mot kända virus-signaturer.")
