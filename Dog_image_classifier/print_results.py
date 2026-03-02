"""Pretty-printing of classification summaries."""


def print_results(results_dic, results_stats_dic, model,
                  print_incorrect_dogs=False, print_incorrect_breed=False):
    """Display a human-readable summary of the statistics and optional
    misclassifications.

    Parameters mirror those in the original assignment:
    ``results_dic``      : dictionary of results produced by the classifier
    ``results_stats_dic``: statistics dictionary from
                           ``calculates_results_stats``
    ``model``            : architecture string
    ``print_incorrect_dogs`` : if True, list images where the dog/not-dog
                                classification was wrong
    ``print_incorrect_breed``: if True, list images where the breed was wrong
    """
    print(f"Model: {model}")
    print(f"Total images: {results_stats_dic['n_images']}")
    print(f"Dog images: {results_stats_dic['n_dogs_img']}; ``Not dog``: {results_stats_dic['n_notdogs_img']}")
    print(f"Pct correct dogs: {results_stats_dic['pct_correct_dogs']:.1f}")
    print(f"Pct correct breeds: {results_stats_dic['pct_correct_breed']:.1f}")
    print(f"Pct correct not-dogs: {results_stats_dic['pct_correct_notdogs']:.1f}")
    print(f"Pct label matches: {results_stats_dic['pct_match']:.1f}\n")

    if print_incorrect_dogs:
        print("=== Misclassified dog/not-dog ===")
        for fname, vals in results_dic.items():
            if vals[3] != vals[4]:
                print(f'{fname}: pet="{vals[0]}" classifier="{vals[1]}"')
    if print_incorrect_breed:
        print("=== Misclassified breeds ===")
        for fname, vals in results_dic.items():
            if vals[3] and vals[4] and not vals[2]:
                print(f'{fname}: pet="{vals[0]}" classifier="{vals[1]}"')
