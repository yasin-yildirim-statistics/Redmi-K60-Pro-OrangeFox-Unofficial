# Redmi K60 Pro (`socrates`) — OrangeFox Recovery (Unofficial)

Unofficial **OrangeFox R11.3** port for **Redmi K60 Pro (`socrates`, SM8550)** running **LineageOS 24.0 (Android 17, Kernel `5.15.223`)**, with working touchscreen, KeyMint V2 `/data` pattern/PIN decryption, `/sdcard` access, English default UI, and optional KernelSU-Next OTA / ROM-flash integration.

> **Disclaimer:** This is an **unofficial** community port. It is not affiliated with or endorsed by the official OrangeFox team. Flash at your own risk.

## Versions (Releases)
Each iteration is published separately in **[Releases](../../releases)** so you can choose the exact version you want:

- **`v1.0`** — Clean initial working LineageOS 24.0 port (`2026-11-01` patch, English default UI, working touch & `/data` decryption, no extra UI mods).
- **`v1.1`** — Updated to `2026-12-01` security patch, adds built-in **"Install KernelSU Next after flashing"** checkbox on the ROM install screen, plus `Socrates_Keep_OrangeFox_KSU.zip` (v2.0 Auto-OTA KernelSU-Next & OrangeFox protector module).

## Installation

### Fastboot
```bash
fastboot flash recovery_a OrangeFox_R11.3_socrates_LOS24.img
fastboot reboot bootloader
fastboot flash recovery_b OrangeFox_R11.3_socrates_LOS24.img
fastboot reboot recovery
```

### From Existing Recovery
Flash the `*_flashable.zip` directly inside TWRP / OrangeFox (writes to both `recovery_a` and `recovery_b`).

## Build Tools
Included in [`tools/`](tools/): `twrp_tool.py`, `build_ofox_los24.py`, and `build_ksu_protector.py`.
