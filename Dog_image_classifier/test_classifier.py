"""Unit tests for the pet image classifier modules."""

import os
import unittest

from get_input_args import get_input_args
from get_pet_labels import get_pet_labels
from classifier import classify_image
from classify_images import classify_images
from adjust_results4_isadog import adjust_results4_isadog
from calculates_results_stats import calculates_results_stats


class TestClassifierModules(unittest.TestCase):
    def test_get_pet_labels(self):
        labels = get_pet_labels('pet_images/')
        self.assertIsInstance(labels, dict)
        # expect at least one known file
        self.assertIn('Boston_terrier_02259.jpg', labels)
        self.assertEqual(labels['Boston_terrier_02259.jpg'][0], 'boston terrier')

    def test_classify_image(self):
        # this is a smoke test - we just ensure it returns a string
        label = classify_image('pet_images/Collie_03797.jpg', 'vgg')
        self.assertIsInstance(label, str)

    def test_classify_images_dict(self):
        # create a temporary directory containing only one image file
        import tempfile
        from PIL import Image
        import io, sys
        with tempfile.TemporaryDirectory() as td:
            fname = os.path.join(td, 'test.jpg')
            im = Image.new('RGB', (224, 224), color='white')
            im.save(fname)
            results = {'test.jpg': ['labrador']}
            # capture printed output
            captured = io.StringIO()
            stdout_orig = sys.stdout
            sys.stdout = captured
            classify_images(td, results, 'vgg')
            sys.stdout = stdout_orig
            output = captured.getvalue()
            # make sure the printed line contains filename and a label
            self.assertIn('test.jpg', output)
            self.assertEqual(len(results['test.jpg']), 3)

    def test_adjust_and_stats(self):
        results = {'a.jpg': ['boston terrier', 'boston terrier', 1]}
        with open('dognames.txt', 'w') as f:
            f.write('boston terrier\n')
        adjust_results4_isadog(results, 'dognames.txt')
        stats = calculates_results_stats(results)
        self.assertEqual(stats['n_images'], 1)
        os.remove('dognames.txt')

    def test_input_args_defaults(self):
        # call parser with no args; ensure defaults are set
        import sys
        argv_backup = sys.argv[:]
        sys.argv = ['check_images.py']
        try:
            args = get_input_args()
            self.assertEqual(args.dir, 'pet_images/')
            self.assertEqual(args.arch, 'vgg')
        finally:
            sys.argv = argv_backup

    def test_pet_labels_output_and_count(self):
        # verify get_pet_labels prints the dictionary and returns 40 entries
        import io, sys
        captured = io.StringIO()
        stdout_orig = sys.stdout
        sys.stdout = captured
        labels = get_pet_labels('pet_images/')
        sys.stdout = stdout_orig
        output = captured.getvalue().strip()
        self.assertIsInstance(labels, dict)
        self.assertEqual(len(labels), 40)
        # output should look like a dict literal with keys and labels
        self.assertTrue(output.startswith('{') and output.endswith('}'))

    def test_main_runtime_prints(self):
        # invoking main() should print a total elapsed runtime line
        import io, sys
        captured = io.StringIO()
        stdout_orig = sys.stdout
        stderr_orig = sys.stderr
        argv_backup = sys.argv[:]
        sys.stdout = captured
        sys.stderr = captured
        # create a minimal dogfile so adjust_results4_isadog can run
        dogfile_path = 'dognames.txt'
        with open(dogfile_path, 'w') as f:
            f.write('beagle\n')
        sys.argv = ['check_images.py', '--dogfile', dogfile_path]
        import check_images
        try:
            check_images.main()
        finally:
            sys.stdout = stdout_orig
            sys.stderr = stderr_orig
            sys.argv = argv_backup
        output = captured.getvalue()
        self.assertIn('Total elapsed runtime', output)


if __name__ == '__main__':
    unittest.main()
