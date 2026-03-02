"""Utility to annotate classification results with dog/not-dog flags."""

from typing import Dict, List


def adjust_results4_isadog(results: Dict[str, List], dogfile: str) -> None:
    """Extend each results entry with ``pet_is_dog`` and ``classifier_is_dog``.

    Parameters
    ----------
    results : dict
        Mapping ``{filename: [...]}``; each value list must already contain
        the pet label at index 0 and classifier label at index 1.
    dogfile : str
        Path to a text file containing valid dog names, one per line.
    """
    dogs = set()
    with open(dogfile) as f:
        for line in f:
            dogs.add(line.strip().lower())

    for entry in results.values():
        pet_lbl = entry[0]
        class_lbl = entry[1]
        pet_is_dog = 1 if pet_lbl in dogs else 0
        class_is_dog = 1 if any(tok.strip() in dogs for tok in class_lbl.split(',')) else 0
        entry.extend([pet_is_dog, class_is_dog])
