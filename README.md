# ovos-media-plugin-vlc
<!-- agent-hint
covers: what the plugin does, install, the config for ovos-media, the two config keys, links into docs/
source: pyproject.toml, ovos_media_plugin_vlc/__init__.py, ovos_media_plugin_vlc/audio.py
generated: no
verify: python3 docs/check_examples.py
see: docs/index.md
-->

This plugin plays audio and video through libVLC, with the `python-vlc` bindings. [ovos-media](https://github.com/OpenVoiceOS/ovos-media) loads it as an audio backend and as a video backend. The legacy `ovos-audio` service loads it as an audio service.

## Install

```bash
uv pip install --prerelease=allow ovos-media-plugin-vlc
```

Every release of this package on PyPI is a prerelease, so the command needs `--prerelease=allow`.

The plugin requires `ovos-plugin-manager` 3.1.0a1 or later. The stable releases `ovos-core` 2.1.1 and `ovos-audio` 1.2.0 require a version below 3.0. Use the plugin with prereleases of the OpenVoiceOS packages.

1. Install the plugin in the environment of `ovos-media` or `ovos-audio`.
2. Install libVLC on the system. See [System requirements](docs/requirements.md).
3. Restart the service.

## Configuration

This config for ovos-media selects VLC for audio and video. Put it in `~/.config/mycroft/mycroft.conf`:

```json
{
  "media": {
    "preferred_audio_services": ["vlc"],
    "preferred_video_services": ["vlc"],
    "audio_players": {
      "vlc": {"module": "ovos-media-audio-plugin-vlc"}
    },
    "video_players": {
      "vlc": {"module": "ovos-media-video-plugin-vlc"}
    }
  }
}
```

The plugin reads two keys from its entry:

| Key | Default | Effect |
| :--- | :--- | :--- |
| `low_volume` | `30` | The VLC volume while the track is ducked |
| `fullscreen` | `true` | Video backend only: switch the video output to full screen |

[Configuration](docs/configuration.md) gives the names that select the backend. Turn off the legacy audio service when you run ovos-media, as [Getting started](https://github.com/OpenVoiceOS/ovos-media/blob/dev/docs/getting-started.md) of ovos-media shows. For the legacy service, see [Legacy ovos-audio](docs/legacy-audio.md).

## Documentation

| Page | What you get there |
| :--- | :--- |
| [System requirements](docs/requirements.md) | What the machine needs for playback |
| [Configuration](docs/configuration.md) | Every key that the plugin reads, and the names that select it |
| [Playback events](docs/events.md) | Which `PlaybackEvent` the plugin reports, and when |
| [Legacy ovos-audio](docs/legacy-audio.md) | The `mycroft.plugin.audioservice` entry point |
| [Known limits](docs/limits.md) | Limits that a user can meet |
| [Media plugins in the OVOS technical manual](https://openvoiceos.github.io/beta-technical-manual/media-plugins/) | This plugin next to the other playback plugins |

## License

Apache-2.0. See [LICENSE](LICENSE).
