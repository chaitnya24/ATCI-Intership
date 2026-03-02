"""Compute summary statistics from the classification results."""

from typing import Dict, List


def calculates_results_stats(results: Dict[str, List]) -> Dict[str, float]:
    """Generate counts and percentages from the results dictionary.

    Each entry in ``results`` should be a list containing at least:
    ``[pet_label, classifier_label, match_flag, pet_is_dog, classifier_is_dog]``.

    Returns a dictionary with the following keys:
    * ``n_images``              : total number of images
    * ``n_dogs_img``            : number of images that are dogs
    * ``n_notdogs_img``         : number of images that are not dogs
    * ``n_match``               : number of label matches
    * ``n_correct_dogs``        : correctly classified dog images
    * ``n_correct_notdogs``     : correctly classified non-dog images
    * ``n_correct_breed``       : correctly classified dog breeds
    * ``pct_match``             : percentage of label matches
    * ``pct_correct_dogs``      : percentage of correctly classified dogs
    * ``pct_correct_breed``     : percentage of correctly classified breeds
    * ``pct_correct_notdogs``   : percentage of correctly classified non-dogs
    """
    stats = {
        'n_images': 0,
        'n_dogs_img': 0,
        'n_notdogs_img': 0,
        'n_match': 0,
        'n_correct_dogs': 0,
        'n_correct_notdogs': 0,
        'n_correct_breed': 0,
    }

    for v in results.values():
        stats['n_images'] += 1
        pet_is_dog = v[3]
        class_is_dog = v[4]
        match = v[2]

        if pet_is_dog:
            stats['n_dogs_img'] += 1
            if class_is_dog:
                stats['n_correct_dogs'] += 1
            if match:
                stats['n_correct_breed'] += 1
        else:
            stats['n_notdogs_img'] += 1
            if not class_is_dog:
                stats['n_correct_notdogs'] += 1
        if match:
            stats['n_match'] += 1

    stats['pct_match'] = (stats['n_match'] / stats['n_images'] * 100) if stats['n_images'] else 0.0
    stats['pct_correct_dogs'] = (stats['n_correct_dogs'] / stats['n_dogs_img'] * 100) if stats['n_dogs_img'] else 0.0
    stats['pct_correct_breed'] = (stats['n_correct_breed'] / stats['n_dogs_img'] * 100) if stats['n_dogs_img'] else 0.0
    stats['pct_correct_notdogs'] = (stats['n_correct_notdogs'] / stats['n_notdogs_img'] * 100) if stats['n_notdogs_img'] else 0.0

    return stats
