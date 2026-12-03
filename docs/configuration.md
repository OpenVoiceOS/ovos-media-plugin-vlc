# Configuration
<!-- agent-hint
covers: every config key that the vlc plugin reads, with its default and the line that reads it
source: ovos_media_plugin_vlc/__init__.py:VlcBaseService._init_vlc
generated: no
verify: f=ovos_media_plugin_vlc/__init__.py; grep -q "self.config.get('low_volume', 30)" $f && grep -q 'self.config.get("fullscreen", True)' $f && grep -q 'self.player.audio_set_volume(100)' $f && grep -q '^ovos-media-video-plugin-vlc = ' pyproject.toml && python3 -c "import json,re; [json.loads(b) for b in re.findall(r'\x60\x60\x60json\n(.*?)\x60\x60\x60', open('docs/configuration.md').read(), re.S)]"
see: events.md
-->

This page lists every key that the plugin reads from its config entry, and shows a config for ovos-media that selects VLC for audio and video.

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
3. Name the backend in `preferred_audio_services` or `preferred_video_services`. ovos-media accepts the key of a `*_players` entry, one of its `aliases`, or the entry-point name of the plugin. The match is case-sensitive.
4. Restart ovos-media. It reads the `*_players` entries once at start-up.

The entry key always matches. An entry with no `aliases` also matches its `module` value. An entry with `aliases` matches its key and those aliases, and not its `module` value. Thus the entry `vlc` with `"aliases": ["VLC"]` matches `"vlc"` and `"VLC"`, and does not match `"ovos-media-audio-plugin-vlc"`.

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
| `fullscreen` | `true` | video only | Switch the video window to full screen when the backend starts | `_init_vlc`: `self.config.get("fullscreen", True)` |

The normal volume is fixed at `100`. The plugin sets it at start and in `restore_volume()`, and no key changes it.

---
[← System requirements](requirements.md) · [Home](index.md) · [Playback events →](events.md)
