from __future__ import annotations

from argparse import ArgumentParser, Namespace

try:
    from .audio_device_switcher import AudioDeviceSwitcher
# Allows running this file directly as a script.
except ImportError:
    from audio_device_switcher import AudioDeviceSwitcher


def register_args(parser: ArgumentParser) -> None:
    parser.add_argument(
        "--switch-audio-device",
        type=str,
        help="Switch the audio output device to the specified device name.",
    )


def run(args: Namespace) -> None:
    if args.switch_audio_device:
        switcher = AudioDeviceSwitcher()
        switcher.switch(args.switch_audio_device)


if __name__ == "__main__":
    parser = ArgumentParser(description="Audio Device Switcher Addon")
    register_args(parser)
    run(parser.parse_args())
