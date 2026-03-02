"""Functions for extracting labels from pet image filenames."""

import os


def get_pet_labels(directory: str) -> dict:
    """Build a dictionary of image filename -> pet label.

    Filenames are assumed to contain the true label of the pet separated
    by underscores; non-alphabetic tokens are ignored. The resulting label is
    returned in lower case with leading/trailing whitespace removed.

    Parameters
    ----------
    directory : str
        Path to the folder that contains the image files.

    Returns
    -------
    dict
        A mapping ``{filename: [pet_label]}`` for all non-hidden files in the
        specified directory.
    """
    labels = {}
    for fname in os.listdir(directory):
        if fname.startswith('.'):
            continue
        name, _ = os.path.splitext(fname)
        parts = [p for p in name.lower().split('_') if p.isalpha()]
        petname = " ".join(parts).strip()
        labels[fname] = [petname]
    # display the dictionary so that callers can see the keys and labels
    print(labels)
    return labels
