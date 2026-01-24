import warnings

from pycaw.constants import DEVICE_STATE, EDataFlow
from pycaw.utils import AudioDevice, AudioUtilities
from typing import List


class AudioDeviceSwitcher:

    def switch(self, device_name: str) -> None:
        print(f"Searching for device named '{device_name}'...")
        device = self.__get_device(device_name)

        if device is None:
            print("Device named 'headphones' not found.")
            exit(1)

        print(f"Device found, setting as default...")
        self.__set_default_device(device)

    def __get_active_output_devices(self) -> List[AudioDevice]:
        # suppress COMError warnings
        with warnings.catch_warnings():
            warnings.simplefilter("ignore", UserWarning)
            return AudioUtilities.GetAllDevices(
                data_flow=EDataFlow.eRender.value,
                device_state=DEVICE_STATE.ACTIVE.value,
            )

    def __get_default_device(self) -> AudioDevice | None:
        return AudioUtilities.GetSpeakers()

    def __set_default_device(self, device: AudioDevice) -> None:
        AudioUtilities.SetDefaultDevice(device.id)

    def __get_device(self, name: str) -> AudioDevice | None:
        active_output_devices = self.__get_active_output_devices()
        for device in active_output_devices:
            friendly_base = device.FriendlyName.split("(")[0].strip()
            if friendly_base == name:
                return device

        return None
