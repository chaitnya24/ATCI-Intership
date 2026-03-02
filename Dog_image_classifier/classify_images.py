"""Batch classification of all images in a directory.

This module provides ``classify_images`` which updates a results dictionary
in-place by adding the predicted label and a flag indicating whether the
prediction matches the true label.
"""

import os
from classifier import classify_image


def classify_images(directory: str, results: dict, arch: str) -> None:
    """Classify every image file in ``directory`` and update ``results``.

    Parameters
    ----------
    directory : str
        Path containing the image files to classify.
    results : dict
        Mapping ``{filename: [true_label]}``; the function will append
        ``[classifier_label, match_flag]`` to each value list.
    arch : str
        One of ``'vgg'``, ``'alexnet'`` or ``'resnet'`` specifying the CNN
        architecture to use.
    """
    for fname in os.listdir(directory):
        if fname.startswith('.'):
            continue
        path = os.path.join(directory, fname)
        prediction = classify_image(path, arch).lower().strip()
        actual = results[fname][0]
        match = 1 if actual in prediction else 0
        results[fname].extend([prediction, match])
        # print each result so the caller can verify labels are stored correctly
        print(f"{fname}: {prediction}")
