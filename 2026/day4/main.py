RED = "r"
ORANGE = "o"
YELLOW = "y"
GREEN = "g"
BLUE = "b"
VIOLET = "v"

COLORS = [RED, ORANGE, YELLOW, GREEN, BLUE, VIOLET]

ILLEGIBLE = "?"

test_barcodes = ["rgbrgbrgbr", "?rv", "o??v???y", "??bg?v??", "??b?????", "???"]
test_answers  = [3, 2, 5, 4, 1, 1]

def nb_unique_colors(b: str) -> int:
    s = set(b)
    if ILLEGIBLE in s:
        return len(s)-1
    return len(s)

def is_fully_illegible(b: str) -> bool:
    for c in b:
        if c in COLORS:
            return False
    return True

def replace_char(s: str, idx: int, new_char: str) -> str:
    if idx == len(s)-1:
        return s[:idx] + new_char
    return s[:idx] + new_char + s[idx+1:]

def solve(b: str) -> int:
    if is_fully_illegible(b):
        return 1
    
    k = nb_unique_colors(b)
    while k < len(b):
        # First pass
        candidate = b[:k]
        while len(candidate) < len(b):
            candidate += b[:k]
        candidate = candidate[:len(b)]

        # Is there already a problem with the first pass ?
        has_problem = False
        for i, c in enumerate(b):
            if c in COLORS and candidate[i] != ILLEGIBLE and candidate[i] != c:
                has_problem = True
                break
        if has_problem:
            k += 1
            continue

        for i, c in enumerate(b):
            if c in COLORS and candidate[i] == ILLEGIBLE:
                for j in range(i%k, len(b), k):
                    candidate = replace_char(candidate, j, c)

        # Is there a problem with the second pass ?
        for i, c in enumerate(b):
            if c in COLORS and candidate[i] != ILLEGIBLE and candidate[i] != c:
                has_problem = True
                break
        if has_problem:
            k += 1
            continue

        # No problem ? -> k is the answer
        return k
    
    return len(b)

if __name__ == "__main__":
    with open("barcodes.txt", "r") as f:
        print("opened", f.name)
        barcodes = f.read().split("\n")

        # part 1
        total = 0
        for barcode in barcodes:
            total += solve(barcode)
        print("part 1:", total)

        # part 2
        barcode = ""
        for b in barcodes:
            barcode += b
        print("part 2:", solve(barcode))