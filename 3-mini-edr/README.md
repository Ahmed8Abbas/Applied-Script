\# Övning 3 – AV/EDR Malware Test \& Telemetri



\## Beskrivning

I denna övning testas hur Windows Defender (AV/EDR) reagerar på en känd men ofarlig EICAR-testsignatur. Python-skriptet kontrollerar operativsystemet, beräknar SHA-256-hashen, skriver EICAR-filen till disk och verifierar om skyddet tar bort eller karantänsätter den. PowerShell-skriptet hämtar därefter motsvarande säkerhetsloggar från Windows Defender.



\## Körning

1\. Kör Python-testskriptet i PowerShell:

&#x20;  ```powershell

&#x20;  python .\\av-test.py

&#x20;  ```

2\. Hämta telemetri från Windows Defender (Event ID 1116 \& 1117):

&#x20;  ```powershell

&#x20;  .\\get-telemetry.ps1

&#x20;  ```



\## Resultat \& Analys

\* \*\*Hotnamn:\*\* `Virus:DOS/EICAR\_Test\_File`

\* \*\*Åtgärd:\*\* `Karantän` (registrerat i Event ID 1117 efter detektion i Event ID 1116)

\* \*\*SHA-256:\*\* `275a021bbfb6489e54d471899f7db9d1663fc695ec2fe2a2c4538aabf651fd0f`



\## Skärmdump

!\[Körning, Event Viewer och VirusTotal](dump.png)



