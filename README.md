# pycaw-audio-device-switcher

Lightweight wrapper that uses `pycaw` to switch audio output devices on Windows.

This add-on provides a small command-line interface and helper scripts to select audio devices (for example: headphones or speakers) programmatically.

## Setup

```powershell
choco install visualcpp-build-tools
scoop install python
scoop install pipx

python3 -m venv .venv
python -m pip install --upgrade pip
pip install -r requirements.txt
```

Add to your PowerShell profile, e.g. `$PROFILE`:
```powershell
function Sys-Switch-Headphones { sys switch headphones }
function Sys-Switch-Speakers { sys switch speakers }
```
