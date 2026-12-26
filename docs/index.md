# ovos-media-plugin-vlc documentation
<!-- agent-hint
covers: the reading order of the docs and one line for each page
source: docs/, pyproject.toml
generated: no
verify: python3 docs/check_examples.py
see: ../README.md
-->

This plugin lets ovos-media and ovos-audio play files and streams through libVLC.

The plugin supplies 3 backends: `ovos-media-audio-plugin-vlc`, `ovos-media-video-plugin-vlc` and the legacy `ovos_vlc`.

## Quickstart

Install the plugin as the [README](../README.md#install) shows. This config for ovos-media selects the two backends by their entry-point names:

```json
{
  "media": {
    "preferred_audio_services": ["ovos-media-audio-plugin-vlc"],
    "preferred_video_services": ["ovos-media-video-plugin-vlc"]
  }
}
```

By default, ovos-media loads every installed backend plugin that drives a local player. Thus this config needs no `audio_players` or `video_players` entry.

## Pages

| Page | What you get there |
| :--- | :--- |
| [System requirements](requirements.md) | libVLC, the URI schemes, and what the tests cover |
| [Configuration](configuration.md) | Every key that the plugin reads, with its default and the line that reads it |
| [Playback events](events.md) | Which `PlaybackEvent` the plugin reports, and the libVLC event behind each one |
| [Legacy ovos-audio](legacy-audio.md) | The `mycroft.plugin.audioservice` entry point and its config |
| [Known limits](limits.md) | Limits that a user can meet |

## Related pages in ovos-media

- [Playback backends](https://github.com/OpenVoiceOS/ovos-media/blob/dev/docs/backends.md)
- [Backend events](https://github.com/OpenVoiceOS/ovos-media/blob/dev/docs/backend-events.md)
- [Configuration reference](https://github.com/OpenVoiceOS/ovos-media/blob/dev/docs/configuration.md)
- [Ecosystem](https://github.com/OpenVoiceOS/ovos-media/blob/dev/docs/ecosystem.md)
