# Legacy ovos-audio
<!-- agent-hint
covers: the mycroft.plugin.audioservice entry point, its config and how it reports playback to ovos-audio
source: pyproject.toml, ovos_media_plugin_vlc/audio.py:load_service, ovos_media_plugin_vlc/audio.py:VLCAudioService
generated: no
verify: grep -q '^ovos_vlc = "ovos_media_plugin_vlc.audio"' pyproject.toml && grep -q "in \['vlc', 'ovos_vlc'\]" ovos_media_plugin_vlc/audio.py && grep -q "backends\[b\].get('active', True)" ovos_media_plugin_vlc/audio.py && python3 -c "import json,re; [json.loads(b) for b in re.findall(r'\x60\x60\x60json\n(.*?)\x60\x60\x60', open('docs/legacy-audio.md').read(), re.S)]"
see: limits.md
-->

This page tells you how to use the plugin with the legacy `ovos-audio` service instead of ovos-media.

## Example

```json
{
  "Audio": {
    "backends": {
      "vlc": {"type": "vlc", "active": true, "low_volume": 30}
    }
  }
}
```

## Steps

1. Install the plugin in the environment of `ovos-audio`.
2. Add a backend entry with `"type": "vlc"` (or `"ovos_vlc"`) under `Audio.backends`.
3. Restart ovos-audio.

## Reference

| Item | Value |
| :--- | :--- |
| Entry-point group | `mycroft.plugin.audioservice` |
| Entry-point name | `ovos_vlc`, which points to the module `ovos_media_plugin_vlc.audio` |
| Loader | `load_service(base_config, bus)` makes one `VLCAudioService` for each matching entry in `backends` |
| Accepted `type` values | `vlc`, `ovos_vlc` |
| `active` default | `true` |
| Keys | `low_volume` (default `30`). The legacy service is audio only, so it ignores `fullscreen`. |

When no entry matches, `load_service` logs `No VLC backends have been configured` and returns no service.

The legacy class uses the same libVLC engine. It binds its own reporter, which turns each `PlaybackEvent` into a legacy `AudioBackend` call:

| Event | Call |
| :--- | :--- |
| `TRACK_START` | `_track_start_callback(title)`, with the URI when the track has no title |
| `END_OF_MEDIA` | `_track_start_callback(None)`; with no callback, `ocp_stop()` |
| `ERROR` | `ocp_error()` |
| `STOPPED` | none |

---
[← Playback events](events.md) · [Home](index.md) · [Known limits →](limits.md)
