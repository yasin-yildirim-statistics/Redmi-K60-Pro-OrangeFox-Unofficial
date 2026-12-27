# Redmi K60 Pro (`socrates`) — OrangeFox Recovery (Unofficial)

Unofficial **OrangeFox R11.3** port for **Redmi K60 Pro (`socrates`, SM8550)** with working touchscreen, KeyMint V2 `/data` pattern/PIN decryption, `/sdcard` access, English default UI, and optional KernelSU-Next integration.

> [!WARNING]
> **Unofficial Build & Disclaimer**
> - This is an **unofficial** community port and is not affiliated with or endorsed by the official OrangeFox team.
> - **Tested Environment:** Built and tested exclusively on **LineageOS 24.0 (Android 17, Kernel `5.15.223`)**. It has **not been tested on other custom ROMs or stock HyperOS/MIUI** — compatibility on other ROMs is not guaranteed.
> - **Use at Your Own Risk:** You are solely responsible for any **data loss, bootloops, bricked devices, or other issues** that may occur from flashing or using these files. Always back up your important data before proceeding.

## Versions (Releases)
Each iteration is published separately in **[Releases](../../releases)** so you can choose the exact version you prefer:

- **`v1.0`** — Clean initial working port (`2026-11-01` patch, English default UI, working touch & `/data` decryption, no extra UI mods).
- **`v1.1`** — Updated to `2026-12-01` security patch, adds built-in **"Install KernelSU Next after flashing"** checkbox on the ROM install screen, plus `Socrates_Keep_OrangeFox_KSU.zip` (v2.0 Auto-OTA KernelSU-Next & OrangeFox protector module).
- **`v1.2`** — Updated built-in `/FFiles/KernelSU/KernelSU_Next_Installer.zip` with the latest `ksud` (`android13-5.15` LKM) so both Fox Addons and the ROM-flash checkbox work cleanly on `socrates`.
- **`v1.3`** — Built-in KernelSU-Next installer now patches **both `init_boot_a` and `init_boot_b`** (fixes A/B slot switch during ROM flash), and includes **`Socrates_Keep_OrangeFox_KSU.zip` v3.0** (`--kmi android13-5.15` + `blockdev --setrw` fix for A/B OTA survival).

## Installation

### Fastboot
```bash
fastboot flash recovery_a OrangeFox_R11.3_socrates_LOS24_v1.2.img
fastboot reboot bootloader
fastboot flash recovery_b OrangeFox_R11.3_socrates_LOS24_v1.2.img
fastboot reboot recovery
```

### From Existing Recovery
Flash the `*_flashable.zip` directly inside TWRP / OrangeFox (writes to both `recovery_a` and `recovery_b`).

## Build Tools
Included in [`tools/`](tools/): `twrp_tool.py`, `build_ofox_los24.py`, and `build_ksu_protector.py`.
