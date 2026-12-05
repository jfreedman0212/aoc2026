from sys import stdin
from itertools import product, batched


def replace_illegible(barcode: str, items: tuple) -> str:
    next_item_index = 0
    new_barcode = ""
    for character in barcode:
        if character != "?":
            new_barcode += character
        else:
            new_barcode += items[next_item_index]
            next_item_index += 1
    return new_barcode


def find_shortest_repeating_length(barcode: str) -> int:
    for i in range(1, len(barcode)):
        batches = list(batched(barcode, i))
        batch_to_check = batches[0]
        is_pattern = True
        for batch in batches[1:]:
            if batch == batch_to_check:
                continue
            if (
                len(batch) < len(batch_to_check)
                and batch == batch_to_check[: len(batch)]
            ):
                continue
            is_pattern = False
            break
        if is_pattern:
            return len(batch_to_check)
    return len(barcode)


barcodes = ["".join(line.strip() for line in stdin)]

count = 0

for barcode in barcodes:
    colors_in_barcode = set(barcode)
    # treat _all_ question marks if each letter
    # was a single color. which means that it
    # could be simplified down to one character.
    if colors_in_barcode == {"?"}:
        count += 1
        continue
    # same if it's all question marks, but one _type_
    # of color appears at least once. that can be simplified
    # down to one character.
    if "?" in colors_in_barcode and len(colors_in_barcode) == 2:
        count += 1
        continue
    if len(colors_in_barcode) == 1:
        count += 1
        continue

    # otherwise... we brute force it!
    count += min(
        find_shortest_repeating_length(replace_illegible(barcode, perm))
        for perm in product(colors_in_barcode - {"?"}, repeat=barcode.count("?"))
    )

print("Total Count =", count)
