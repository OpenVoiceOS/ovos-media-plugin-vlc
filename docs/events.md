# Playback events
<!-- agent-hint
covers: which PlaybackEvent the vlc backends report, and the libVLC event behind each one
source: ovos_media_plugin_vlc/__init__.py:VlcBaseService
generated: no
verify: f=ovos_media_plugin_vlc/__init__.py; grep -q 'vlc.EventType.MediaPlayerPlaying' $f && grep -q 'vlc.EventType.MediaPlayerEndReached' $f && grep -q 'vlc.EventType.MediaPlayerEncounteredError' $f && grep -q 'vlc.EventType.MediaPlayerStopped' $f && grep -q 'error="libvlc reported a playback error"' $f && ! grep -q 'PlaybackEvent.PAUSED' $f
see: legacy-audio.md
-->

This page tells you which `PlaybackEvent` the ovos-media backends of this plugin report, and which libVLC event causes each one. The legacy `ovos_vlc` service turns the same events into other callbacks; see [Legacy ovos-audio](legacy-audio.md).

## Example

A track that plays to its end gives this sequence:

```text
load_track(uri)  -> sets the media, returns True, reports nothing
play()           -> libVLC sends MediaPlayerPlaying -> TRACK_START(uri)
                    libVLC sends MediaPlayerEndReached -> END_OF_MEDIA(uri)
                    libVLC sends MediaPlayerStopped -> nothing, no stop was requested
```

A track that ovos-media stops gives this sequence. The stop works while the track plays, is paused or is still opening. It does nothing when no track is active:

```text
stop()           -> player.stop()
                    libVLC sends MediaPlayerStopped -> STOPPED(uri)
```

## How the plugin reports

The plugin never sends playback state on the message bus. It calls `self.report(...)` or `self.report_track_end(...)` from `ovos-plugin-manager`. ovos-media binds a reporter and drives its own state machine from these calls. The ovos-media page [Backend events](https://github.com/OpenVoiceOS/ovos-media/blob/dev/docs/backend-events.md) tells what the daemon does with each event.

libVLC 3.0 also sends `MediaPlayerStopped` when the input thread ends after an end or an error. The plugin reports a `MediaPlayerStopped` only after a call to `stop()`, so a natural end is not reported twice.

## Reference

| Event | When | libVLC event | Code |
| :--- | :--- | :--- | :--- |
| `TRACK_START` | The player enters the Playing state | `MediaPlayerPlaying` | `track_start` |
| `END_OF_MEDIA` | The track ends with no stop request | `MediaPlayerEndReached` | `track_ended` |
| `ERROR` | libVLC reports an error. Payload: `libvlc reported a playback error` | `MediaPlayerEncounteredError` | `track_error` |
| `STOPPED` | The player stops after `stop()` | `MediaPlayerStopped` | `track_stopped` |

The plugin reports `TRACK_START` for the first `MediaPlayerPlaying` after `play()`. The plugin does not report `PAUSED` or `RESUMED`. Each event carries the URI of the last `load_track` call.

`load_track` reports nothing and returns `True`. libVLC opens the media only at `play()`, so a bad URI shows as `ERROR` after `play()`.

---
[← Configuration](configuration.md) · [Home](index.md) · [Legacy ovos-audio →](legacy-audio.md)
