"""The legacy track start callback of VLCAudioService, with the fake libVLC."""
import sys
import unittest
from unittest.mock import MagicMock, patch

sys.modules.setdefault("vlc", MagicMock())

from ovos_utils.fakebus import FakeBus

import ovos_media_plugin_vlc
from ovos_media_plugin_vlc.audio import VLCAudioService

from fake_libvlc import make_vlc

A = "file:///music/a.mp3"


class TestLegacyTrackStartCallback(unittest.TestCase):
    def setUp(self):
        self.vlc, self.players = make_vlc()
        patcher = patch.object(ovos_media_plugin_vlc, "vlc", self.vlc)
        patcher.start()
        self.addCleanup(patcher.stop)
        self.svc = VLCAudioService({}, FakeBus())
        self.player = self.players[-1]
        self.calls = []
        self.svc.set_track_start_callback(self.calls.append)

    def test_callback_gets_the_title(self):
        self.svc.load_track(A)
        title = {self.vlc.Meta.Title: "Song Title"}
        self.player.media.get_meta = title.get
        self.svc.play()
        self.assertEqual(self.calls, ["Song Title"])

    def test_callback_gets_the_uri_when_there_is_no_title(self):
        self.svc.load_track(A)
        self.svc.play()
        self.assertEqual(self.calls, [A])

    def test_end_of_media_calls_the_callback_with_none(self):
        self.svc.load_track(A)
        self.svc.play()
        self.calls.clear()
        self.player.natural_end()
        self.assertEqual(self.calls, [None])


if __name__ == "__main__":
    unittest.main()
