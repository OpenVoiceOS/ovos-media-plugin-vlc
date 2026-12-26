# Legacy ovos-audio
<!-- agent-hint
covers: the mycroft.plugin.audioservice entry point, its config and how it reports playback to ovos-audio
source: pyproject.toml, ovos_media_plugin_vlc/audio.py:load_service, ovos_media_plugin_vlc/audio.py:VLCAudioService
generated: no
verify: python3 docs/check_examples.py
see: limits.md
-->

This page tells you how to use the plugin with the legacy `ovos-audio` service instead of ovos-media.

## Example

```json
{
  "Audio": {
    "default-backend": "vlc",
    "backends": {
      "vlc": {"type": "ovos_vlc", "active": true, "low_volume": 30}
    }
  }
}
```

## Steps

1. Install the plugin in the environment of `ovos-audio`, as the [README](../README.md#install) shows. Use an `ovos-audio` prerelease, because `ovos-audio` 1.2.0 requires `ovos-plugin-manager` below 3.0. The tests of this plugin require `ovos-audio>=2.2.10a2`.
2. Keep `enable_old_audioservice` at `true`, which is its default.
3. Add a backend entry with `"type": "ovos_vlc"` (or `"vlc"`) under `Audio.backends`. The default configuration of `ovos-config` has such an entry with the name `vlc` and `low_volume` `50`.
4. To make VLC the default player, set `Audio.default-backend` to the name of the entry.
5. Restart ovos-audio.

## Reference

| Item | Value |
| :--- | :--- |
| Entry-point group | `mycroft.plugin.audioservice` |
| Entry-point name | `ovos_vlc`, which points to the module `ovos_media_plugin_vlc.audio` |
| Loader | `load_service(base_config, bus)` makes one `VLCAudioService` for each matching entry in `backends` |
| Backend name | The key of the entry |
| Accepted `type` values | `vlc`, `ovos_vlc` |
| `active` default | `true` |
| Keys | `low_volume` (default `30`). The legacy service is audio only, so it ignores `fullscreen`. |

When no entry matches, `load_service` logs `No VLC backends have been configured` and returns no service.

The legacy class uses the same libVLC engine. It binds its own reporter, which turns each `PlaybackEvent` into a legacy `AudioBackend` call:

| Event | Call | Result in `ovos-audio` |
| :--- | :--- | :--- |
| `TRACK_START` | `_track_start_callback(title)`, with the URI when the track has no title | Emits `mycroft.audio.playing_track` |
| `END_OF_MEDIA` | `_track_start_callback(None)`; with no callback, `ocp_stop()` | Emits `mycroft.audio.queue_end` |
| `ERROR` | `ocp_error()` | No callback. `ocp_error()` reports `INVALID_MEDIA` on `ovos.common_play.media.state` |
| `STOPPED` | none | No callback |

`load_track` of the legacy class also emits the `AudioBackend` state messages `ovos.common_play.media.state` and `ovos.common_play.track.state`.

---
[← Playback events](events.md) · [Home](index.md) · [Known limits →](limits.md)
