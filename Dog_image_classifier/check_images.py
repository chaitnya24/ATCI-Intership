"""Main entry point for the pet image classifier.

Implements the command‑line tool used by the supplied shell scripts.  The
module pulls together a sequence of helper functions from the other
modules in the project and prints a summary report to stdout.
"""

import time

from get_input_args import get_input_args
from get_pet_labels import get_pet_labels
from classify_images import classify_images
from adjust_results4_isadog import adjust_results4_isadog
from calculates_results_stats import calculates_results_stats
from print_results import print_results


def main():
    start_time = time.time()
    args = get_input_args()

    # build dictionary of true labels
    results = get_pet_labels(args.dir)

    # classify each image and compare with the true label
    classify_images(args.dir, results, args.arch)

    # mark which labels correspond to dogs
    adjust_results4_isadog(results, args.dogfile)

    # compute statistics and display the report
    stats = calculates_results_stats(results)
    print_results(results, stats, args.arch,
                  print_incorrect_dogs=True,
                  print_incorrect_breed=True)

    end_time = time.time()
    tot_time = end_time - start_time
    print(f"\nTotal elapsed runtime: {tot_time:.2f} seconds")

if __name__ == "__main__":
    main()
