"""Functional engineering checks. None are speech recognition or accuracy benchmarks."""

import hashlib
import io
import sys
import tempfile
import unittest
from unittest import mock
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from evaluation import accuracy, edit_distance, normalize
from provision_models import provision, verify_file
from benchmark_asr import validate_fixtures


class EvaluationTests(unittest.TestCase):
    def test_word_insert_delete_and_substitute(self):
        self.assertEqual(accuracy("hello world", "hello")['wer'], 0.5)
        self.assertEqual(accuracy("hello", "hello there")['wer'], 1.0)
        self.assertEqual(edit_distance(["a"], ["b"]), 1)

    def test_malayalam_marks_and_mixed_script_survive(self):
        text = "നമസ്കാരം, Hello!"
        self.assertEqual(normalize(text), "നമസ്കാരം hello")
        self.assertEqual(accuracy(text, "നമസ്കാരം hello")['cer'], 0.0)

    def test_unicode_normalization(self):
        self.assertEqual(accuracy("café", "cafe\u0301")['wer'], 0.0)

    def test_missing_or_empty_reference_not_perfect_accuracy(self):
        self.assertIsNone(accuracy(None, "anything")['wer'])
        with self.assertRaises(ValueError):
            accuracy("...", "anything")

    def test_character_denominator_and_empty_hypothesis(self):
        self.assertEqual(accuracy("abc", "ab")['cer'], 1 / 3)
        self.assertEqual(accuracy("a b", "")['wer'], 1.0)


class ProvisionTests(unittest.TestCase):
    def setUp(self):
        self.scratch = tempfile.TemporaryDirectory()
        self.directory = Path(self.scratch.name)
        self.model = {'id': 'engineering-test-only', 'file': 'sample.bin', 'size_bytes': 3,
                      'sha256': hashlib.sha256(b'abc').hexdigest(),
                      'download_url': 'https://example.invalid/engineering-test-only'}

    def tearDown(self):
        self.scratch.cleanup()

    def test_checks_actual_bytes(self):
        path = self.directory / 'sample.bin'
        path.write_bytes(b'abc')
        self.assertEqual(verify_file(path, self.model)['integrity'], 'verified-local-bytes')
        path.write_bytes(b'abd')
        with self.assertRaises(ValueError):
            verify_file(path, self.model)

    def test_rejects_partial_size(self):
        path = self.directory / 'sample.bin'
        path.write_bytes(b'ab')
        with self.assertRaises(ValueError):
            verify_file(path, self.model)

    def test_missing_does_not_implicitly_download(self):
        with self.assertRaises(FileNotFoundError):
            provision(self.model, self.directory)

    def test_corrupt_download_never_installed_and_temporary_removed(self):
        with mock.patch('urllib.request.urlopen', return_value=io.BytesIO(b'abd')):
            with self.assertRaises(ValueError):
                provision(self.model, self.directory, download=True)
        self.assertEqual(list(self.directory.iterdir()), [])

    def test_verified_fixture_installed_atomically(self):
        with mock.patch('urllib.request.urlopen', return_value=io.BytesIO(b'abc')):
            result = provision(self.model, self.directory, download=True)
        self.assertEqual(result['bytes'], 3)
        self.assertEqual((self.directory / 'sample.bin').read_bytes(), b'abc')
        self.assertEqual(len(list(self.directory.iterdir())), 1)


class AuthorizationTests(unittest.TestCase):
    def test_pending_template_refused_before_inference(self):
        import json
        template = Path(__file__).with_name('fixtures.manifest.example.json')
        with self.assertRaisesRegex(ValueError, 'not confirmed'):
            validate_fixtures(json.loads(template.read_text()), template.parent)


if __name__ == '__main__':
    unittest.main()
