import hashlib
from datetime import datetime

def secure_log(data):
    timestamp = str(datetime.now())
    log = f"{timestamp} | {data}"

    # Hash for integrity
    hash_val = hashlib.sha256(log.encode()).hexdigest()

    with open("log.txt", "a") as f:
        f.write(f"{log} | HASH: {hash_val}\n")