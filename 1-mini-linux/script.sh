#!/bin/bash

echo "************************************************************"
echo "  Välkommen till mitt RECON-skript för Linux-miljö"
echo "  Körs av: $(whoami) | Datum: $(date)"
echo "************************************************************"

echo -e "\n[+] 1. SYSTEMINFORMATION (OS & Kernel)"
uname -a
cat /etc/os-release | grep PRETTY_NAME

echo -e "\n[+] 2. ANVÄNDARE & BEHÖRIGHETER"
id
who

echo -e "\n[+] 3. HÅRDVARA (CPU & RAM)"
lscpu | grep "Model name"
free -h

echo -e "\n[+] 4. LAGRINGSUTRYMME"
df -h /

echo -e "\n[+] 5. NÄTVERK & IP-ADRESSER"
hostname -I
ip route | grep default

echo -e "\n[+] 6. AKTIVA PROCESSER (TOPP 5)"
ps aux --sort=-%mem | head -n 6

[+] SÄKERHETSKONTROLL (PrivEsc)
# Hämtat från LinPEAS: Sök efter SUID-binärer
echo "SUID-filer:"; find / -perm -4000 2>/dev/null
# Hämtat från LinPEAS: Sök efter skrivbara filer i /etc
echo "Skrivbara filer i /etc:"; find /etc -writable -type f 2>/dev/null
