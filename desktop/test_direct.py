import tempfile
import unittest
from pathlib import Path
from unittest.mock import Mock, patch

from core_engine import OmniStreamEngine


class DownloadTest(unittest.TestCase):
    def test_direct(self):
        for body, size, abort, ok in [(b"abc", "3", False, True),
                                      (b"abc", None, False, True),
                                      (b"a", "3", False, False),
                                      (b"", None, False, False),
                                      (b"abc", "3", True, False)]:
            with self.subTest(body=body, size=size, abort=abort), tempfile.TemporaryDirectory() as folder:
                path = Path(folder) / "video.mp4"
                path.write_bytes(b"old")
                with patch("urllib.request.urlopen") as request:
                    response = request.return_value.__enter__.return_value
                    response.getheader.return_value = size
                    response.read.side_effect = [body, b""]
                    args = Mock(_is_aborted=abort), {"url": "https://example.org/video"}, str(path)
                    if ok:
                        OmniStreamEngine._download_direct_file(*args)
                    else:
                        self.assertRaises((RuntimeError, IOError), OmniStreamEngine._download_direct_file, *args)
                self.assertEqual(path.read_bytes(), body if ok else b"old")
                self.assertEqual(list(Path(folder).iterdir()), [path])
