#!/usr/bin/env python3
"""
Build LineageOS 24.0 (Android 17, patch 2026-11-01) compatible OrangeFox R11.3 images
for Redmi K60 Pro (socrates) using lessons learned from TWRP porting:
- Strips 317 obsolete HyperOS 5.15.78 .ko modules (LOS vendor_boot loads 327 5.15.223 modules)
- Uses proven Boot Header v4 layout (hdr_sz=1584, sig_sz=4096, os=14.0.0, patch=2099-12, AVB0 at 128)
- Produces v1 (with KeyMint props aligned to Android 17 / 2026-11-01) and v1_origprops (backup)
"""
import os
import shutil
import subprocess
import sys

OFOX_ROOT = r"f:\Kisisel\Mobile_own\Socrates\Porting\OrangeFox_Port"
TWRP_TOOL = r"f:\Kisisel\Mobile_own\Socrates\Porting\TWRP_Port\twrp_tool.py"
WORK_ORIG = os.path.join(OFOX_ROOT, "work_ofox_orig")
WORK_V1 = os.path.join(OFOX_ROOT, "work_ofox_v1")
OUT_V1 = os.path.join(OFOX_ROOT, "OrangeFox_R11.3_socrates_LOS24_v1.img")
OUT_ORIGPROPS = os.path.join(OFOX_ROOT, "OrangeFox_R11.3_socrates_LOS24_v1_origprops.img")


def main():
    if os.path.exists(WORK_V1):
        shutil.rmtree(WORK_V1)
    shutil.copytree(WORK_ORIG, WORK_V1)

    prop_path = os.path.join(WORK_V1, "ramdisk", "prop.default")
    with open(prop_path, "r", encoding="utf-8") as f:
        lines = f.readlines()

    replacements = {
        "ro.build.version.release=": "ro.build.version.release=17\n",
        "ro.build.version.security_patch=": "ro.build.version.security_patch=2026-11-01\n",
        "ro.vendor.build.security_patch=": "ro.vendor.build.security_patch=2026-11-01\n",
    }
    new_lines = []
    changed = 0
    for line in lines:
        matched = False
        for prefix, repl in replacements.items():
            if line.startswith(prefix):
                new_lines.append(repl)
                changed += 1
                matched = True
                break
        if not matched:
            new_lines.append(line)

    with open(prop_path, "w", encoding="utf-8", newline="\n") as f:
        f.writelines(new_lines)
    print(f"Updated {changed} KeyMint/version props in work_ofox_v1/ramdisk/prop.default")

    for work_dir, out_img in [(WORK_V1, OUT_V1), (WORK_ORIG, OUT_ORIGPROPS)]:
        subprocess.run(
            [sys.executable, TWRP_TOOL, "pack", work_dir, out_img, "--strip-modules"],
            check=True,
        )
        subprocess.run(
            [sys.executable, TWRP_TOOL, "verify", out_img],
            check=True,
        )


if __name__ == "__main__":
    main()
