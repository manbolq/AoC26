def get_n_ins(barcode):
    for n in range(1, len(barcode)):
        instructions = ["?"]*n
        for i,c in enumerate(barcode):
            if c != "?" and instructions[i % n] == "?":
                instructions[i % n] = c
            elif c != "?" and instructions[i % n] != c:
                break
        else:
            return n
    return len(barcode)
            

barcodes = "".join(list(map(str.strip, open("input","r").readlines())))
# barcodes = "".join(list(map(str.strip, open("testinput","r").readlines())))
print(get_n_ins(barcodes))