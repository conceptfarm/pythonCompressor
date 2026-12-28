import os
import sys
import tempfile
import types
import unittest

# Stub PyQt5-dependent lib.Threading.Callbacks for headless unit testing
if "lib.Threading" not in sys.modules:
    threading_stub = types.ModuleType("lib.Threading")

    class _DummyCallbacks:
        def setlog(self, msg):
            pass

    threading_stub.Callbacks = _DummyCallbacks
    sys.modules["lib.Threading"] = threading_stub

from lib.FFMpeg import FFMpegSettings


class TestFFMpegSequenceParsing(unittest.TestCase):
    def test_name_with_underscore_and_dot_before_frame_number(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            for i in range(4):
                open(os.path.join(tmpdir, f"name_a_.{i:04d}.png"), "wb").close()
            settings = FFMpegSettings(
                ffmpegLocation="ffmpeg",
                exportPath=tmpdir,
                framesDirPath=tmpdir,
                codec="UTvideo",
                nameFrom="File",
            )
            cmd = settings.buildFFMPEGcmd()
            self.assertIsNotNone(cmd)
            self.assertIn("name_a_.%04d.png", cmd)
            self.assertIn(os.path.join(tmpdir, "name_a.avi"), cmd)

    def test_missing_frame_returns_none(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            for i in (0, 2):
                open(os.path.join(tmpdir, f"shot_b_{i:04d}.png"), "wb").close()
            settings = FFMpegSettings(
                ffmpegLocation="ffmpeg",
                exportPath=tmpdir,
                framesDirPath=tmpdir,
                codec="UTvideo",
                nameFrom="File",
            )
            self.assertIsNone(settings.buildFFMPEGcmd())


if __name__ == "__main__":
    unittest.main()
