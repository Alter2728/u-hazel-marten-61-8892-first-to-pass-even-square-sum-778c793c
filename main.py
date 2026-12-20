import glob
import os


def main():
    (path,) = glob.glob("/input/*")
    with open(path, "rb") as f:
        data = f.read()
    total = 0
    even_digits = b"02468"
    for tok in data.split():
        if tok[-1] in even_digits:
            n = int(tok)
            total += n * n
    out = "/output/" + os.path.basename(path)[:-3] + ".out"
    with open(out, "w") as f:
        f.write(str(total) + "\n")
    os.chmod(out, 0o644)


main()
