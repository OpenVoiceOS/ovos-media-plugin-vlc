# Known limits
<!-- agent-hint
covers: the known limits of the vlc plugin, each with its code line
source: ovos_media_plugin_vlc/__init__.py, ovos_media_plugin_vlc/audio.py
generated: no
verify: f=ovos_media_plugin_vlc/__init__.py; grep -q 'if self._track_active:' $f && grep -q 'self.player.audio_set_volume(100)' $f && grep -q "return \['file', 'http', 'https'\]" $f && grep -q "get('name', \"track\")" ovos_media_plugin_vlc/audio.py
see: index.md
-->

This page lists the limits of the plugin that a user can meet. The GitHub repository has issues turned off, so the table names the code line for each limit.

## Example

```bash
grep -n "_track_active" ovos_media_plugin_vlc/__init__.py
```

This command shows where the plugin tracks an active track, which `_stop()` tests before it stops the player.

## Limits

| Limit | Where |
| :--- | :--- |
| The plugin does not report `PAUSED` or `RESUMED`, also when a user pauses in the VLC window. | `VlcBaseService` |
| The normal volume is fixed at `100`. No key changes it. | `VlcBaseService.restore_volume` |
| The plugin accepts only the `file`, `http` and `https` schemes, though libVLC plays more. | `supported_uris()` |
| The legacy service passes the name `"track"` to `_track_start_callback`, because `track_info()` has no `name` key. | `VLCAudioService._report_legacy` |
| Real playback needs libVLC. The unit tests use a fake `vlc` module. | [System requirements](requirements.md) |

---
[← Legacy ovos-audio](legacy-audio.md) · [Home](index.md)
