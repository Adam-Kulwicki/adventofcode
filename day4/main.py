barcodes = open("input.txt").read().splitlines()

def test_col(parts):
    for i in range(len(parts[0])):
        col = {part[i] for part in parts if i < len(part) and part[i] != "?"}
        if len(col) > 1:
            return False
    return True

def construct(parts):
    result = ""
    for i in range(len(parts[0])):
        col = {part[i] for part in parts if i < len(part) and part[i] != "?"}
        if len(col) == 1:
            result += col.pop()
        else:
            result += "r"
    return result

def instrictions(barcode):
    for i in range(1,len(barcode)+1):
        if barcode == "?"*len(barcode):
            return "r"
        parts = [barcode[j:j+i] for j in range(0, len(barcode), i)]
        if test_col(parts):
            return construct(parts)
            break

# FIRST STAR
how_many = 0
for barcode in barcodes:
    how_many += len(instrictions(barcode))

print(how_many)


# SECOND STAR
barcode = barcodes = "".join(open("input.txt").read().splitlines())

print(len(instrictions(barcode)))