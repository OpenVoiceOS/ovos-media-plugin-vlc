# Known limits
<!-- agent-hint
covers: the known limits of the vlc plugin, each with the code that causes it
source: ovos_media_plugin_vlc/__init__.py, ovos_media_plugin_vlc/audio.py
generated: no
verify: python3 docs/check_examples.py
see: index.md
-->

This page lists the limits of the plugin that a user can meet. Each row names the code that causes the limit.

| Limit | Where |
| :--- | :--- |
| The plugin does not report `PAUSED` or `RESUMED`. | `VlcBaseService._init_vlc` attaches no pause event |
| `restore_volume()` sets the volume to `100`, not to the volume before the duck. No key changes this value, and the plugin does not read `initial_volume`. | `VlcBaseService.restore_volume` |
| The plugin accepts only the `file`, `http` and `https` schemes. | `VlcBaseService.supported_uris` |
| `track_info()` gives only the album, the artist and the title that libVLC reads from the media. | `VlcBaseService.track_info` |
| On the legacy service, the next track of a list does not start at the end of a track. `mycroft.audio.service.next` starts it. | `VLCAudioService._report_legacy` |
| The legacy service ignores `repeat`. | `VLCAudioService.play` |

---
[← Legacy ovos-audio](legacy-audio.md) · [Home](index.md)
