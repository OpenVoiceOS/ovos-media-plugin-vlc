# Known limits
<!-- agent-hint
covers: the known limits of the vlc plugin, each with its code line
source: ovos_media_plugin_vlc/__init__.py, ovos_media_plugin_vlc/audio.py
generated: no
verify: f=ovos_media_plugin_vlc/__init__.py; grep -q 'if self.player.is_playing():' $f && grep -q 'self.player.audio_set_volume(100)' $f && grep -q "return \['file', 'http', 'https'\]" $f && grep -q "get('name', \"track\")" ovos_media_plugin_vlc/audio.py
see: index.md
-->

This page lists the limits of the plugin that a user can meet. The GitHub repository has issues turned off, so the table names the code line for each limit.

## Example

```bash
grep -n "is_playing" ovos_media_plugin_vlc/__init__.py
```

This command shows the check that `_stop()` makes before it stops the player.

## Limits

| Limit | Where |
| :--- | :--- |
| `_stop()` stops the player only when `is_playing()` is true. libVLC returns false for a paused track, so a stop while paused returns `False` and the player keeps the track. | `VlcBaseService._stop` |
| `TRACK_START` follows each `MediaPlayerPlaying` event. libVLC sends that event again after a resume, so the plugin reports a second `TRACK_START` for the same track ([OpenVoiceOS/ovos-media#274](https://github.com/OpenVoiceOS/ovos-media/issues/274)). The conformance tests cover a resume and mark this result as an expected failure. | `VlcBaseService.track_start` |
| The plugin does not report `PAUSED` or `RESUMED`, also when a user pauses in the VLC window. | `VlcBaseService` |
| The normal volume is fixed at `100`. No key changes it. | `VlcBaseService.restore_volume` |
| The plugin accepts only the `file`, `http` and `https` schemes, though libVLC plays more. | `supported_uris()` |
| The legacy service passes the name `"track"` to `_track_start_callback`, because `track_info()` has no `name` key. | `VLCAudioService._report_legacy` |
| Real playback needs libVLC. The unit tests use a fake `vlc` module. | [System requirements](requirements.md) |

---
[← Legacy ovos-audio](legacy-audio.md) · [Home](index.md)
