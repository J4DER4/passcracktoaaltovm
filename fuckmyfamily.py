import hashlib

hashes = []
with open("hash3.txt", "r") as f:
    for line in f:
        parts = line.strip().split(":")
        if len(parts) == 2:
            hashes.append((parts[0], parts[1]))


wordlist = []
with open("wordlist4.txt", "r", encoding="utf8", errors="ignore") as f:
    for line in f:
        wordlist.append(line.strip())

i = 1
for stored_hash, salt in hashes:
    for password in wordlist:
        s = "potPlantSalt" + password + salt
        h = hashlib.sha256(s.encode()).hexdigest()[:32]
        if h == stored_hash:
            print(f"found: {password} for hash {stored_hash} with salt {salt}")
            break

    print(f"progress: {i} - {len(hashes)}")
    i += 1
