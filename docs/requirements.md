# System requirements
<!-- agent-hint
covers: what the machine needs for real VLC playback, the URI schemes, and what the tests cover
source: ovos_media_plugin_vlc/__init__.py:VlcBaseService, pyproject.toml
generated: no
verify: grep -q "return \['file', 'http', 'https'\]" ovos_media_plugin_vlc/__init__.py && grep -q '"python-vlc>=1.1.2"' pyproject.toml && grep -q 'vlc.Instance("--no-video")' ovos_media_plugin_vlc/__init__.py
see: configuration.md
-->

This page tells you what the machine needs before the plugin can play a track.

## Example

```bash
python3 -c "import vlc; print(vlc.libvlc_get_version())"
```

When this command prints a version, `python-vlc` found libVLC. When it raises an error, install VLC or the libVLC package of your system first.

## Steps

1. Install libVLC. The `python-vlc` package contains only the bindings, not the library. Real playback needs the library.
2. Install the plugin in the same Python environment as ovos-media or ovos-audio.
3. For video, run the service in a session that has a display. VLC opens its own window.

## Reference

| Item | Value | Source |
| :--- | :--- | :--- |
| System library | libVLC | `python-vlc` loads it when Python imports `vlc` |
| Python dependencies | `ovos-plugin-manager>=3.1.0a1,<4.0.0`, `python-vlc>=1.1.2` | `pyproject.toml` |
| URI schemes | `file`, `http`, `https` | `supported_uris()` |
| Seek | yes (`can_seek = True`) | `VlcBaseService` |
| Pause | yes (`can_pause = True`) | `VlcBaseService` |
| Audio instance | `vlc.Instance("--no-video")` | `_init_vlc` |
| Video instance | `vlc.Instance("")` | `_init_vlc` |

Each backend makes one libVLC instance and one media player when ovos-media loads it. The plugin imports `vlc` at module level, so on a machine with no libVLC the import fails and no VLC backend loads.

## What the tests cover

The tests in `test/unittests/` replace the `vlc` module with a fake. The fake sends events in the order of the libVLC 3.0 source (`test/unittests/fake_libvlc.py` names the source lines). This order comes from a read of the source, not from a run of real libVLC. No unit test plays a file through a real libVLC. The end-to-end test in `test/test_e2e.py` drives the audio backend through the `OCPPlayerHarness` of ovoscope. `test/unittests/test_conformance.py` runs the [MediaBackend conformance harness](https://github.com/OpenVoiceOS/ovoscope/blob/dev/docs/media-backend-conformance.md) of ovoscope against the audio and the video backend.

---
[Home](index.md) · [Configuration →](configuration.md)
