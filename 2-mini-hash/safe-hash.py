#!/usr/bin/env python3
import hashlib
import secrets
import string

NO_PASS = 10
PWD_LGT = 11

for _ in range(NO_PASS):
    pwd = ''.join(secrets.choice(string.digits) for _ in range(PWD_LGT))
    md5_hash = hashlib.md5(pwd.encode()).hexdigest()
    print(md5_hash)
