from zipfile import ZipFile

with ZipFile("whitehouse_secrets.zip") as zf:
    AMPasswords = open("Ashley-Madison.txt", "r")
    passwords = AMPasswords.read().split()
    count = 0
    for x in passwords:
        try:
            zf.extractall(pwd=x.encode("utf-8"))
            print("Password found:", x)
            break
        except:
            count += 1
            if count % 10000 == 0:
                print(count, x)


