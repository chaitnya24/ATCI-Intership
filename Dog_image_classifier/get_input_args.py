"""Command line argument parsing for the pet image classifier."""

import argparse


def get_input_args():
    """Parse command line options and return the populated namespace.

    The following arguments are supported:

    * ``--dir``   : path to folder containing pet images (default 'pet_images/')
    * ``--arch``  : CNN architecture to use (vgg, alexnet, resnet)
    * ``--dogfile`` : text file that contains dog names (default 'dognames.txt')

    Returns
    -------
    argparse.Namespace
        The parsed arguments with attributes ``dir``, ``arch`` and ``dogfile``.
    """
    parser = argparse.ArgumentParser(
        description="classify pet images using a pretrained CNN architecture"
    )
    parser.add_argument(
        "--dir",
        type=str,
        default="pet_images/",
        help="directory containing pet image files",
    )
    parser.add_argument(
        "--arch",
        type=str,
        default="vgg",
        choices=["vgg", "alexnet", "resnet"],
        help="CNN model architecture to use for classification",
    )
    parser.add_argument(
        "--dogfile",
        type=str,
        default="dognames.txt",
        help="file listing valid dog names (one per line)",
    )
    return parser.parse_args()
