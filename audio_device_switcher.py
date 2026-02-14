from __future__ import annotations

import sys
import warnings

from pycaw import constants as pycaw_constants
from pycaw import utils as pycaw_utils

AudioDevice = pycaw_utils.AudioDevice
AudioUtilities = pycaw_utils.AudioUtilities


class AudioDeviceSwitcher:
    def switch(self, device_name: str) -> None:
        print(f"Searching for device named '{device_name}'...")
        device = self.__get_device(device_name)

        if device is None:
            print(f"Device named '{device_name}' not found.")
            sys.exit(1)

        print(f"Device found, setting as default...")
        self.__set_default_device(device)

    def __get_active_output_devices(self) -> list[AudioDevice]:
        # suppress COMError warnings
        with warnings.catch_warnings():
            warnings.simplefilter("ignore", UserWarning)
            return AudioUtilities.GetAllDevices(
                data_flow=pycaw_constants.EDataFlow.eRender.value,
                device_state=pycaw_constants.DEVICE_STATE.ACTIVE.value,
            )

    def __get_default_device(self) -> AudioDevice | None:
        return AudioUtilities.GetSpeakers()

    def __set_default_device(self, device: AudioDevice) -> None:
        AudioUtilities.SetDefaultDevice(device.id)

    def __get_device(self, name: str) -> AudioDevice | None:
        query = name.strip().lower()
        active_output_devices = self.__get_active_output_devices()

        normalized: list[tuple[str, AudioDevice]] = []
        for device in active_output_devices:
            friendly_base = device.FriendlyName.split("(")[0].strip()
            normalized.append((friendly_base.strip().lower(), device))

        # 1) Exact, case-insensitive match.
        for friendly_norm, device in normalized:
            if friendly_norm == query:
                return device

        # 2) Substring match (helps when the system device name includes extra words).
        partial_matches = [
            device for friendly_norm, device in normalized if query and query in friendly_norm
        ]
        if len(partial_matches) == 1:
            return partial_matches[0]

        if len(partial_matches) > 1:
            print(f"Multiple devices matched '{name}'. Be more specific. Candidates:")
            for device in partial_matches:
                print(f"- {device.FriendlyName}")

        return None
