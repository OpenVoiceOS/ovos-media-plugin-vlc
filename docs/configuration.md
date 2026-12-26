# Configuration
<!-- agent-hint
covers: every config key that the vlc plugin reads, its default, and the names that select the backend
source: ovos_media_plugin_vlc/__init__.py:VlcBaseService._init_vlc
generated: no
verify: python3 docs/check_examples.py
see: events.md
-->

This page lists every key that the plugin reads from its config entry. It also shows a config for ovos-media that selects VLC for audio and video.

## Example

```json
{
  "media": {
    "preferred_audio_services": ["vlc"],
    "preferred_video_services": ["vlc"],
    "audio_players": {
      "vlc": {
        "module": "ovos-media-audio-plugin-vlc",
        "aliases": ["vlc", "VLC"],
        "low_volume": 20
      }
    },
    "video_players": {
      "vlc": {
        "module": "ovos-media-video-plugin-vlc",
        "fullscreen": false
      }
    }
  }
}
```

## Steps

1. Put the `media` block in `~/.config/mycroft/mycroft.conf`.
2. Give each entry the `module` key. Its value is the entry-point name from `pyproject.toml`.
3. Name the backend in `preferred_audio_services` or `preferred_video_services`.
4. Restart ovos-media. It reads the `*_players` entries once at start-up.

## Names that select the backend

The match of a name in a preferred list is case-sensitive.

| Config | Names that match |
| :--- | :--- |
| An entry with `aliases` | The entry key and those aliases |
| An entry with no `aliases` | The entry key, the `module` value and `vlc` |
| No entry | The entry-point name and `vlc` |

The short name `vlc` is the part of the entry-point name after `-plugin-`. ovos-media 4.2.8a1 or later accepts it.

By default, ovos-media loads each plugin that drives a local player and that no entry names, with an empty config. Thus the video backend with no entry has `fullscreen` on. ovos-media reads the keys `module`, `aliases` and `active` of an entry. `"active": false` stops the load of the backend.

The ovos-media [Configuration reference](https://github.com/OpenVoiceOS/ovos-media/blob/dev/docs/configuration.md) describes the `media` block in full.

## Reference

### Entry-point names

| Group | Name | Class |
| :--- | :--- | :--- |
| `opm.media.audio` | `ovos-media-audio-plugin-vlc` | `VLCOCPAudioService` |
| `opm.media.video` | `ovos-media-video-plugin-vlc` | `VLCOCPVideoService` |
| `mycroft.plugin.audioservice` | `ovos_vlc` | module `ovos_media_plugin_vlc.audio`, see [Legacy ovos-audio](legacy-audio.md) |

### Plugin keys

| Key | Default | Backends | Effect | Read at |
| :--- | :--- | :--- | :--- | :--- |
| `low_volume` | `30` | all | The VLC volume after `lower_volume()`, which ovos-media calls to duck the track under speech | `_init_vlc`: `self.config.get('low_volume', 30)` |
| `fullscreen` | `true` | video only | Switch the video output to full screen when ovos-media creates the backend | `_init_vlc`: `self.config.get("fullscreen", True)` |

The normal volume is fixed at `100`. The plugin sets it when it creates the backend and in `restore_volume()`, and no key changes it.

---
[← System requirements](requirements.md) · [Home](index.md) · [Playback events →](events.md)
