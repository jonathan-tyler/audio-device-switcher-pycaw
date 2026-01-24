from typing import Any, Optional

class AudioDevice:
    id: str
    FriendlyName: str

class AudioUtilities:
    @staticmethod
    def GetAllDevices(*, data_flow: int, device_state: int) -> list[AudioDevice]: ...
    @staticmethod
    def GetSpeakers() -> Optional[AudioDevice]: ...
    @staticmethod
    def SetDefaultDevice(devId: str, roles: Any | None = None) -> None: ...
