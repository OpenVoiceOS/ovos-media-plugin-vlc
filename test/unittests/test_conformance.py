"""MediaBackend v2 conformance of the VLC backends, with the fake libVLC."""
import sys
import unittest
from unittest.mock import MagicMock, patch

import pytest

sys.modules.setdefault("vlc", MagicMock())

import ovos_media_plugin_vlc
from ovos_media_plugin_vlc import VLCOCPAudioService, VLCOCPVideoService
from ovoscope.media_backend import MediaBackendConformanceHarness

from fake_libvlc import make_vlc


class _VlcConformance(MediaBackendConformanceHarness):
    BACKEND = None
    SUPPORTS_FAILED_START = True
    CHECK_FAILED_START_ORDER = True
    CHECK_RESUME_NO_TRACK_START = True
    # libVLC releases the input of the old track before the next one starts,
    # so the old input sends no late event.
    SUPPORTS_LATE_EVENT = False

    def setUp(self):
        self.vlc, self.players = make_vlc()
        patcher = patch.object(ovos_media_plugin_vlc, "vlc", self.vlc)
        patcher.start()
        self.addCleanup(patcher.stop)
        super().setUp()

    def make_backend(self):
        backend = self.BACKEND({})
        self.player = self.players[-1]
        self.player.hold_start = True
        return backend

    def finish_track(self):
        self.player.natural_end()

    def fail_track(self):
        self.player.error()

    def fail_next_start(self):
        self.player.fail_next_open()

    def settle(self):
        self.player.open_inputs()

    def wait_event(self, event, mark):
        # The held open step of the fake input runs while the test waits.
        self.settle()
        return super().wait_event(event, mark)

    @pytest.mark.xfail(strict=True, reason="OpenVoiceOS/ovos-media#274: "
                       "resume after pause reports a second TRACK_START")
    def test_pause_resume_reports_no_track_start(self):
        super().test_pause_resume_reports_no_track_start()

    @pytest.mark.xfail(strict=True, reason="OpenVoiceOS/ovos-media#273: "
                       "stop() is skipped while the input opens, so the "
                       "track starts and no STOPPED comes")
    def test_stop_during_track_switch_reports_only_stopped(self):
        super().test_stop_during_track_switch_reports_only_stopped()


# The harness marks every subclass as a test class; this one has no backend.
_VlcConformance.__test__ = False


class TestVlcAudioConformance(_VlcConformance):
    BACKEND = VLCOCPAudioService


class TestVlcVideoConformance(_VlcConformance):
    BACKEND = VLCOCPVideoService


if __name__ == "__main__":
    unittest.main()
