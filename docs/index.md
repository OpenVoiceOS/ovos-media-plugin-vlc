# ovos-media-plugin-vlc documentation
<!-- agent-hint
covers: the reading order of the docs and one line for each page
source: docs/
generated: no
verify: diff <(ls docs/*.md | grep -v index.md | xargs -n1 basename | sort) <(grep -o '([a-z0-9-]*\.md)' docs/index.md | tr -d '()' | sort -u)
see: ../README.md
-->

This plugin lets ovos-media and ovos-audio play files and streams through libVLC.

The plugin supplies 3 backends: `ovos-media-audio-plugin-vlc`, `ovos-media-video-plugin-vlc` and the legacy `ovos_vlc`.

## Quickstart

```bash
uv pip install --prerelease=allow ovos-media-plugin-vlc
```

```json
{
  "media": {
    "preferred_audio_services": ["ovos-media-audio-plugin-vlc"],
    "preferred_video_services": ["ovos-media-video-plugin-vlc"]
  }
}
```

ovos-media loads every installed backend plugin, so this config needs no `audio_players` or `video_players` entry. The entry-point names select the backends.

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
