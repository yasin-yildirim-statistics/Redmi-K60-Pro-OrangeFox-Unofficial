## v3.1
- Updated bundled OrangeFox image to v1.4 (includes KernelSU-Next v3.5.0 `ksud` + `android13-5.15_kernelsu.ko`)

## v3.0
- Fixed A/B OTA auto-patching (`--kmi android13-5.15`)
- Added `blockdev --setrw` before `dd` to unlock read-only inactive `recovery` partition after OTA
- Updated bundled OrangeFox image to v1.3 (dual-slot A+B KernelSU-Next installer)
- Added KernelSU-Next in-app OTA update support (`updateJson`)
