# Redmi K60 Pro (socrates) — OrangeFox Recovery (Unofficial)

Unofficial OrangeFox R11.3 port for Redmi K60 Pro (`socrates`).

Built and tested only on LineageOS 24.0 (Android 17, kernel 5.15.223). Not tested on other custom ROMs or HyperOS/MIUI.

This is an unofficial build and not affiliated with the OrangeFox team. Flash at your own risk — back up your data first, I'm not responsible for any data loss or bricked devices.

## What works
- Boot, touch, `/sdcard`
- `/data` decryption (KeyMint V2, PIN/pattern)
- English default language

## Releases
Pick whichever version fits what you need from [Releases](../../releases):

- `v1.0` — Clean initial build (`2026-11-01` patch, no extra UI tweaks)
- `v1.1` — `2026-12-01` patch, added "Install KernelSU Next after flashing" checkbox on the flash screen + KSU OTA protector module
- `v1.2` — Updated built-in `KernelSU_Next_Installer.zip` with latest `ksud` (`android13-5.15`)
- `v1.3` — Built-in KernelSU-Next installer now patches both A and B slots; KSU OTA protector updated to v3.0 (`--kmi android13-5.15` + `blockdev --setrw` fix)
- `v1.4` — Updated built-in KernelSU-Next installer to **v3.5.0** (`ksud` + `android13-5.15_kernelsu.ko`, dual-slot A+B); KSU OTA protector updated to v3.1 with OrangeFox v1.4 image

## Install

Fastboot:
```bash
fastboot flash recovery_a OrangeFox_R11.3_socrates_LOS24_v1.4.img
fastboot reboot bootloader
fastboot flash recovery_b OrangeFox_R11.3_socrates_LOS24_v1.4.img
fastboot reboot recovery
```

Or flash `*_flashable.zip` from recovery (writes both `recovery_a` and `recovery_b`).

Build scripts are in `tools/`.

## More Redmi K60 Pro Mods
- **All Redmi K60 Pro (`socrates`) Mods Hub:** [Ryuketh-Redmi-K60-Pro-Mods](https://github.com/yasin-yildirim-statistics/Ryuketh-Redmi-K60-Pro-Mods)
