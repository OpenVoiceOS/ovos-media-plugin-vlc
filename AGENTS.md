# AGENTS.md

## Purpose

libVLC playback plugin. It supplies an audio and a video backend for ovos-media (MediaBackend v2, `opm.media.audio` and `opm.media.video`) and an audio service for the legacy ovos-audio (`mycroft.plugin.audioservice`).

## Map

| Path | Content |
| :--- | :--- |
| `ovos_media_plugin_vlc/__init__.py` | `VlcBaseService` (the libVLC engine), `VLCOCPAudioService`, `VLCOCPVideoService` |
| `ovos_media_plugin_vlc/audio.py` | Legacy `VLCAudioService` and `load_service` |
| `ovos_media_plugin_vlc/version.py` | Version block. The release automation writes it. |
| `pyproject.toml` | Metadata and entry points |
| `test/unittests/` | Unit tests. `fake_libvlc.py` is a fake `vlc` module with the libVLC 3.0 event order. |
| `test/test_e2e.py` | End-to-end test with ovoscope |
| `docs/` | User docs, start at `docs/index.md` |

## Setup and test

```bash
uv venv && uv pip install --python .venv/bin/python --prerelease=allow -e '.[test]'
.venv/bin/pytest test/
```

## Rules

- Never edit `version.py`.
- The ovos-media backends report playback only through `self.report` and `self.report_track_end`. They send no playback state on the bus.
- `stop()` belongs to the base class. Implement `_stop()`.
- A change to the libVLC event handling keeps `fake_libvlc.py` in step with the libVLC 3.0 source that it cites.
- Docs follow `docs/index.md`. A change to a config key or an event updates `docs/configuration.md` or `docs/events.md` in the same PR.
