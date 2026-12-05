from sys import stdin
import itertools


def find_shortest_repeating_length(barcode: str) -> int:
    for length_of_solution in range(1, len(barcode)):
        zipped_batches = itertools.zip_longest(
            *itertools.batched(barcode, length_of_solution), fillvalue="?"
        )
        colors_in_all_zipped_batches = map(lambda colors: set(colors), zipped_batches)
        is_all_the_same = map(
            lambda colors_in_batch: (
                len(colors_in_batch) == 1
                or ("?" in colors_in_batch and len(colors_in_batch) == 2)
            ),
            colors_in_all_zipped_batches,
        )
        if all(is_all_the_same):
            return length_of_solution

    return len(barcode)


part_1_barcodes = [line.strip() for line in stdin]
part_2_barcode = "".join(part_1_barcodes)

print(
    "Part 1 Answer =",
    sum(find_shortest_repeating_length(barcode) for barcode in part_1_barcodes),
)
print("Part 2 Answer =", find_shortest_repeating_length(part_2_barcode))
