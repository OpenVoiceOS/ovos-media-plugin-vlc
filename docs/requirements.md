# System requirements
<!-- agent-hint
covers: what the machine needs for real VLC playback, the URI schemes, and what the tests cover
source: ovos_media_plugin_vlc/__init__.py:VlcBaseService, pyproject.toml
generated: no
verify: python3 docs/check_examples.py
see: configuration.md
-->

This page tells you what the machine needs before the plugin can play a track.

## Example

```bash
python3 -c "import vlc; print(vlc.libvlc_get_version())"
```

Run this command after you install the plugin, in the Python environment of the service. When the command prints a version, `python-vlc` found libVLC. When it raises an error, install VLC or the libVLC package of your system. Use the full command: on Linux, `import vlc` alone can succeed with no libVLC.

## Steps

1. Install libVLC. The `python-vlc` package contains the Python bindings, not the library. Playback needs the library.
2. Install the plugin in the same Python environment as ovos-media or ovos-audio.
3. For video, run the service in a session that has a display. The plugin gives libVLC no window handle, so libVLC makes the video output.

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

Each backend makes one libVLC instance and one media player when the service creates it. On Linux with no libVLC, `import vlc` can succeed, and the creation of the libVLC instance fails. The service logs the error and loads no VLC backend.

## What the tests cover

No test uses a real libVLC. The tests in `test/unittests/` replace the `vlc` module with a mock or a fake. The fake in `test/unittests/fake_libvlc.py` sends events in the order of the libVLC 3.0 source, and names the source functions. This order comes from a read of the source, not from a run of real libVLC. The end-to-end test in `test/test_e2e.py` uses a mock `vlc` module. It drives the audio backend through the `OCPPlayerHarness` of ovoscope. `test/unittests/test_conformance.py` runs the [MediaBackend conformance harness](https://github.com/OpenVoiceOS/ovoscope/blob/dev/docs/media-backend-conformance.md) of ovoscope against the audio and the video backend.

---
[Home](index.md) · [Configuration →](configuration.md)
