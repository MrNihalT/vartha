"""The preview installer must reject corrupt files without touching a live install."""
import hashlib
import json
from pathlib import Path
import subprocess
import tempfile
import unittest
from unittest.mock import patch
from urllib.parse import urlsplit

import setup_models as setup


class PreviewSetup(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.item = {"path": "download", "size": 4, "sha256": hashlib.sha256(b"good").hexdigest(),
                     "url": "https://example.invalid/test"}
        self.path = self.root / "download"

    def test_manifest(self):
        manifest = json.loads(setup.MANIFEST.read_bytes())
        downloads = manifest["models"] + manifest["wheels"]
        self.assertEqual(len(downloads), len({i["path"] for i in downloads}))
        for item in [manifest["runtime"], *downloads]:
            url = urlsplit(item["url"])
            self.assertEqual(url.scheme, "https")
            self.assertIn(url.hostname, {"github.com", "huggingface.co", "files.pythonhosted.org"})
            self.assertFalse(url.query)
            self.assertRegex(item["sha256"], "^[0-9a-f]{64}$")
            self.assertGreater(item["size"], 0)
        for item in downloads:
            path = Path(item["path"])
            self.assertIn(path.parts[0], {"models", "wheels"})
            self.assertNotIn("..", path.parts)

    @patch("setup_models.subprocess.run")
    def test_cached_verified_file_works_offline(self, run):
        self.path.write_bytes(b"good")
        self.assertEqual(setup.fetch(self.root, self.item), self.path)
        run.assert_not_called()

    @patch("setup_models.subprocess.run")
    def test_corrupt_download_never_installed(self, run):
        self.path.write_bytes(b"old!")
        def corrupt(args):
            self.path.with_suffix(".part").write_bytes(b"evil")
            return subprocess.CompletedProcess(args, 0)
        run.side_effect = corrupt
        with self.assertRaises(ValueError):
            setup.fetch(self.root, self.item)
        self.assertEqual(self.path.read_bytes(), b"old!")

    @patch("setup_models.subprocess.run")
    def test_range_rejected_retries_from_zero(self, run):
        partial = self.path.with_suffix(".part")
        partial.write_bytes(b"go")
        def transfer(args):
            if "--continue-at" in args:
                return subprocess.CompletedProcess(args, 33)
            self.assertFalse(partial.exists())
            partial.write_bytes(b"good")
            return subprocess.CompletedProcess(args, 0)
        run.side_effect = transfer
        self.assertEqual(setup.fetch(self.root, self.item).read_bytes(), b"good")
        self.assertEqual(run.call_count, 2)
        self.assertFalse(partial.exists())
