#!/usr/bin/env python3
import hashlib
import pathlib
import zipfile

OUT_DIR = pathlib.Path(r"f:\Kisisel\Mobile_own\Socrates\Porting\Ready_Recoveries\OrangeFox")
IMG_PATH = OUT_DIR / "OrangeFox_R11.3_socrates_LOS24.img"
ZIP_PATH = OUT_DIR / "Socrates_Keep_OrangeFox_KSU.zip"

sha = hashlib.sha256(IMG_PATH.read_bytes()).hexdigest()

module_prop = """id=socrates_keep_orangefox
name=Socrates OrangeFox + Auto-OTA KSU Protector
version=v3.0
versionCode=3
author=Socrates Porting
description=Keeps OrangeFox R11.3 on recovery_a/b and auto-patches KernelSU-Next + OrangeFox to inactive slot right after A/B OTA updates.
updateJson=https://raw.githubusercontent.com/yasin-yildirim-statistics/Redmi-K60-Pro-OrangeFox-Unofficial/main/update.json
"""

customize_sh = """#!/system/bin/sh
ui_print "****************************************************"
ui_print "  Socrates OrangeFox + Auto-OTA KSU Protector v3.0"
ui_print "****************************************************"
ui_print "- Target slots: recovery_a & recovery_b"
ui_print "- Auto-OTA watcher: patches KernelSU + OrangeFox on inactive slot"
ui_print "- Log file: /data/adb/orangefox_protector.log"
chmod 0755 "$MODPATH/service.sh" "$MODPATH/action.sh"
"""

service_sh = """#!/system/bin/sh
MODDIR="${0%/*}"
IMG="$MODDIR/orangefox.img"
EXPECTED_SHA="$(cat "$MODDIR/orangefox.sha256" 2>/dev/null | tr -d ' \\r\\n')"
LOG="/data/adb/orangefox_protector.log"

log() {
    echo "$(date '+%Y-%m-%d %H:%M:%S') $1" >> "$LOG"
}

check_and_restore_slot() {
    SLOT="$1"
    BLK="/dev/block/by-name/recovery_${SLOT}"
    [ -e "$BLK" ] || return 0
    CUR_SHA="$(sha256sum "$BLK" 2>/dev/null | awk '{print $1}')"
    if [ "$CUR_SHA" = "$EXPECTED_SHA" ]; then
        log "OK: recovery_${SLOT} already has OrangeFox R11.3"
    else
        log "RESTORE: recovery_${SLOT} mismatch (got $CUR_SHA), flashing OrangeFox..."
        blockdev --setrw "$BLK" 2>/dev/null
        if dd if="$IMG" of="$BLK" bs=1048576 2>>"$LOG"; then
            sync
            NEW_SHA="$(sha256sum "$BLK" 2>/dev/null | awk '{print $1}')"
            if [ "$NEW_SHA" = "$EXPECTED_SHA" ]; then
                log "SUCCESS: recovery_${SLOT} restored to OrangeFox R11.3"
            else
                log "ERROR: recovery_${SLOT} verify failed after dd ($NEW_SHA)"
            fi
        else
            log "ERROR: dd failed on recovery_${SLOT}"
        fi
    fi
}

while [ "$(getprop sys.boot_completed)" != "1" ]; do
    sleep 2
done
sleep 5

[ -f "$IMG" ] && [ -n "$EXPECTED_SHA" ] || exit 0

check_and_restore_slot a
check_and_restore_slot b

# Background watcher: auto-patch KernelSU-Next + OrangeFox to inactive slot after A/B OTA
(
    OTA_DONE=0
    log "WATCHER: Listening for update_engine OTA completion..."
    logcat -T 1 -s update_engine:I 2>/dev/null | while IFS= read -r line; do
        case "$line" in
            *"Update successfully applied"*|*"UPDATED_NEED_REBOOT"*)
                if [ "$OTA_DONE" = "0" ]; then
                    OTA_DONE=1
                    log "OTA DETECTED: Patching KernelSU-Next to inactive slot..."
                    sleep 3
                    if /data/adb/ksud boot-patch -u -f --kmi android13-5.15 >> "$LOG" 2>&1; then
                        log "OTA SUCCESS: KernelSU-Next patched to inactive slot!"
                    else
                        log "OTA ERROR: ksud boot-patch -u -f failed!"
                    fi
                    check_and_restore_slot a
                    check_and_restore_slot b
                fi
                ;;
        esac
    done
) &
"""

action_sh = """#!/system/bin/sh
MODDIR="${0%/*}"
echo "- Running OrangeFox Recovery check/restore..."
IMG="$MODDIR/orangefox.img"
EXPECTED_SHA="$(cat "$MODDIR/orangefox.sha256" 2>/dev/null | tr -d ' \\r\\n')"
LOG="/data/adb/orangefox_protector.log"

for SLOT in a b; do
    BLK="/dev/block/by-name/recovery_${SLOT}"
    [ -e "$BLK" ] || continue
    CUR_SHA="$(sha256sum "$BLK" 2>/dev/null | awk '{print $1}')"
    if [ "$CUR_SHA" = "$EXPECTED_SHA" ]; then
        echo "  OK: recovery_${SLOT} has OrangeFox R11.3"
    else
        echo "  RESTORE: flashing OrangeFox to recovery_${SLOT}..."
        dd if="$IMG" of="$BLK" bs=1048576 && sync
    fi
done
echo "- Recent log:"
tail -n 10 "$LOG" 2>/dev/null
"""

with zipfile.ZipFile(ZIP_PATH, "w", compression=zipfile.ZIP_STORED) as zf:
    zf.writestr("module.prop", module_prop)
    zf.writestr("customize.sh", customize_sh)
    zf.writestr("service.sh", service_sh)
    zf.writestr("action.sh", action_sh)
    zf.writestr("orangefox.sha256", sha + "\n")
    zf.write(IMG_PATH, "orangefox.img")

print(f"BUILT v2.0: {ZIP_PATH} (SHA={sha})")
