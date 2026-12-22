# Linux Recon Script (AS20)

Ett Bash-skript som automatiserar grundläggande lokal systemrekognosering (*recon*) i Kali Linux och samlar in information om system, användare, hårdvara, lagring, nätverk och aktiva processer.

## Användning

```bash
chmod +x script.sh
./script.sh
```

## Exempel på utdata

![Skärmdump](dump.png)

## Säkerhetskontroller (LinPEAS)
Följande kommandon har hämtats och anpassats från [LinPEAS (PEASS-ng)](https://github.com):
- `find / -perm -4000 2>/dev/null` (Identifierar SUID-binärer)
- `find /etc -writable -type f 2>/dev/null` (Identifierar skrivbara konfigurationsfiler)
