#!/data/data/com.termux/files/usr/bin/python3

"""
Deblot — Termux debloat tool (no root)
Disables/uninstalls bloatware via `pm` commands for a faster, smoother phone.
"""

import subprocess, sys, json, os, readline, shutil
from pathlib import Path

BACKUP_FILE = Path.home() / ".deblot_backup.json"

BLOATWARE = {
    "facebook": [
        "com.facebook.katana", "com.facebook.orca", "com.facebook.mlite",
        "com.facebook.lite", "com.facebook.manager", "com.facebook.system",
        "com.facebook.appmanager", "com.facebook.services",
    ],
    "google_unnecessary": [
        "com.google.android.apps.maps", "com.google.android.apps.photos",
        "com.google.android.apps.messaging", "com.google.android.apps.docs",
        "com.google.android.apps.slides", "com.google.android.apps.sheets",
        "com.google.android.apps.tachyon", "com.google.android.apps.walletnfcrel",
        "com.google.android.apps.nbu.files", "com.google.android.apps.nbu.paisa.user",
        "com.google.android.apps.recorder", "com.google.android.apps.subscriptions.red",
        "com.google.android.apps.work.oob", "com.google.android.apps.mediashell",
        "com.google.android.apps.youtube.music", "com.google.android.apps.photolab",
        "com.google.android.apps.currents", "com.google.android.apps.books",
        "com.google.android.apps.magazines", "com.google.android.apps.play.games",
        "com.google.android.feedback", "com.google.android.music",
        "com.google.android.videos", "com.google.android.printservice.recommendation",
        "com.google.android.gm", "com.google.android.talk",
        "com.google.ar.core", "com.google.android.play.games",
    ],
    "samsung": [
        "com.samsung.android.bixby.wakeup", "com.samsung.android.bixby.agent",
        "com.samsung.android.bixby.es.global", "com.samsung.android.bixby.service",
        "com.samsung.android.bixby.vision", "com.samsung.android.visionintelligence",
        "com.samsung.android.app.spage", "com.samsung.android.app.social",
        "com.samsung.android.app.routines", "com.samsung.android.app.notes",
        "com.samsung.android.app.sbrowser", "com.samsung.android.app.shealth",
        "com.samsung.android.app.reminder", "com.samsung.android.app.contacts",
        "com.samsung.android.app.clockpack", "com.samsung.android.app.calendar",
        "com.samsung.android.app.memo", "com.samsung.android.app.samsungapps",
        "com.samsung.android.app.vr", "com.samsung.android.app.watchmanager",
        "com.samsung.android.browser", "com.samsung.android.calendar",
        "com.samsung.android.contacts", "com.samsung.android.dialer",
        "com.samsung.android.email.provider", "com.samsung.android.game.gamehome",
        "com.samsung.android.game.gametools", "com.samsung.android.game.gos",
        "com.samsung.android.kgclient", "com.samsung.android.knoxapps",
        "com.samsung.android.messaging", "com.samsung.android.samsungpay",
        "com.samsung.android.scloud", "com.samsung.android.securitymanager",
        "com.samsung.android.smartswitch", "com.samsung.android.spay",
        "com.samsung.android.svoice", "com.samsung.android.tapack",
        "com.samsung.android.themecenter", "com.samsung.android.wallpaper.backup",
        "com.samsung.android.watchbuddy", "com.sec.android.app.sbrowser",
        "com.sec.android.app.shealth", "com.sec.android.app.clockpackage",
        "com.sec.android.app.myfiles", "com.sec.android.app.voicenote",
        "com.sec.android.widgetapp.samsungapps", "com.samsung.android.ardrawing",
        "com.samsung.android.cocktailbarservice",
        "com.samsung.android.app.clipboardedge", "com.samsung.android.app.taskedge",
        "com.samsung.android.mateagent", "com.samsung.android.da.daagent",
        "com.samsung.android.beaconmanager", "com.samsung.android.service.peoplestripe",
    ],
    "xiaomi": [
        "com.miui.notes", "com.miui.gallery", "com.miui.video",
        "com.miui.player", "com.miui.bugreport", "com.miui.analytics",
        "com.miui.yellowpage", "com.miui.miservice", "com.miui.micloudsync",
        "com.miui.hybrid", "com.miui.hybrid.accessory",
        "com.miui.cloudbackup", "com.miui.cloudservice",
        "com.miui.cloudservice.sysbase", "com.miui.screenrecorder",
        "com.miui.fm", "com.miui.compass", "com.miui.calculator",
        "com.miui.weather2", "com.miui.soundrecorder", "com.miui.securitycenter",
        "com.miui.securityadd", "com.miui.cleanmaster", "com.miui.powerkeeper",
        "com.miui.daemon", "com.miui.wmsvc", "com.miui.qr",
        "com.xiaomi.glgm", "com.xiaomi.gamecenter", "com.xiaomi.mipicks",
        "com.xiaomi.midrop", "com.xiaomi.pass", "com.xiaomi.scanner",
        "com.xiaomi.vipaccount", "com.xiaomi.shop", "com.xiaomi.miplay",
        "com.xiaomi.channel", "com.xiaomi.joyose", "com.xiaomi.micloud.sdk",
        "com.xiaomi.location.fused", "com.xiaomi.finddevice",
        "com.android.chrome", "com.android.quicksearchbox",
        "com.miui.huanji", "com.miui.voiceassist", "com.miui.smart.remote",
        "com.miui.miwallpaper", "com.miui.miwallpaper.earth",
        "com.miui.newhome", "com.miui.contentextension",
        "com.miui.touchassistant", "com.miui.voicetrigger",
        "com.xiaomi.discovery", "com.xiaomi.router",
        "com.miui.msa.global", "com.xiaomi.abt",
    ],
    "huawei": [
        "com.huawei.hwid", "com.huawei.hwid.default",
        "com.huawei.appmarket", "com.huawei.android.hwouc",
        "com.huawei.android.totemweather", "com.huawei.android.thememanager",
        "com.huawei.himovie", "com.huawei.himusic",
        "com.huawei.hivideo", "com.huawei.hiwallet",
        "com.huawei.hicloud", "com.huawei.phoneservice",
        "com.huawei.genexy", "com.huawei.hiview",
        "com.huawei.health", "com.huawei.wearable",
        "com.huawei.tips", "com.huawei.hitouch",
        "com.huawei.hicare", "com.huawei.himedia",
        "com.huawei.hwdetect", "com.huawei.android.hsf",
        "com.huawei.hwthermometer", "com.huawei.android.internal.app",
        "com.huawei.hwstartupguide", "com.huawei.mw",
        "com.huawei.search", "com.huawei.trustspace",
        "com.huawei.android.FactorySettings",
    ],
    "oneplus": [
        "net.oneplus.weather", "net.oneplus.otg",
        "net.oneplus.soundrecorder", "net.oneplus.launcher",
        "net.oneplus.keyguard", "net.oneplus.gallery",
        "net.oneplus.forums", "net.oneplus.contacts",
        "net.oneplus.calculator", "net.oneplus.camera",
        "net.oneplus.cloud", "net.oneplus.compass",
        "com.oneplus.twrp", "com.oneplus.screenrecord",
        "com.oneplus.gamespace", "com.oneplus.brickmode",
        "com.oneplus.backuprestore", "com.oem.logkitsdservice",
        "com.oneplus.card", "com.oneplus.diracmaxxaudio",
        "com.oneplus.membership", "com.oneplus.opbugreport",
    ],
    "motorola": [
        "com.motorola.ccc", "com.motorola.genie",
        "com.motorola.motodisplay", "com.motorola.motocare",
        "com.motorola.motochargedash", "com.motorola.motogallery",
        "com.motorola.mototextinput", "com.motorola.widget.weather",
        "com.motorola.timeweatherwidget", "com.motorola.help",
        "com.motorola.settings", "com.motorola.update",
        "com.motorola.filemanager", "com.motorola.moto",
        "com.motorola.brapps", "com.motorola.actions",
        "com.motorola.motocontacts", "com.motorola.dialer",
        "com.motorola.messages", "com.motorola.camera",
        "com.motorola.motocamera2", "com.motorola.audio",
    ],
    "carrier": [
        "com.android.stk", "com.android.stk2",
        "com.sprint.activation", "com.sprint.ce.updater",
        "com.sprint.ecid", "com.sprint.ms.cdm",
        "com.sprint.ms.smf", "com.sprint.phonebooth",
        "com.sprint.sprintinst", "com.sprint.sprintpit",
        "com.sprint.sprintzone", "com.sprint.w.installer",
        "com.sprint.wallet", "com.sprint.wifi",
        "com.att.android.attsmartwifi", "com.att.android.document",
        "com.att.myWireless", "com.att.mobiletransfer",
        "com.att.speedtest", "com.att.tv", "com.att.attmessages",
        "com.tmobile.pr.adapt", "com.tmobile.pay",
        "com.tmobile.cloud", "com.tmobile.vvm.application",
        "com.verizon.messages", "com.verizon.mips",
        "com.verizon.mips.services", "com.verizon.rye",
        "com.verizon.vzwapp", "com.verizon.vzmsignature",
        "com.verizon.weather", "com.verizon.authenticator",
        "com.verizon.android.vznavigator", "com.verizon.llkagent",
        "com.verizon.obdiipermissions", "com.verizon.ims",
    ],
    "misc": [
        "com.android.chrome", "com.android.hotwordenrollment",
        "com.android.hotwordenrollment.okgoogle", "com.android.hotwordenrollment.xgoogle",
        "com.android.printspooler", "com.android.apps.tag",
        "com.android.dreams.phototable", "com.android.wallpaperbackup",
        "com.android.traceur", "com.android.carrierconfig",
        "com.android.managedprovisioning", "com.android.wallpaper.livepicker",
        "com.android.bookmarkprovider", "com.android.cellbroadcastreceiver",
        "com.android.emergency", "com.android.keychain",
        "com.android.location.fused", "com.android.proxyhandler",
        "com.android.server.telecom", "com.android.smspush",
        "com.android.wallpapercropper", "com.dsi.ant.sample.acquirechannels",
        "com.dsi.ant.server", "com.dsi.ant.plugins.antplus",
        "com.sec.bcservice", "com.qualcomm.qcrilmsgtunnel",
        "com.qualcomm.telephony", "com.quicinc.cne.CNEService",
    ],
    "games": [
        "com.king.candycrushsaga", "com.king.candycrushsodasaga",
        "com.king.farmheroessaga", "com.rovio.angrybirds",
        "com.rovio.angrybirds2", "com.rovio.angrybirdsstarwars",
        "com.king.petrescuesaga", "com.king.petrescue",
        "com.activision.callofduty.shooter", "com.pubg.imobile",
        "com.netease.mrzh", "com.netease.laoguang",
        "com.zhiliaoapp.musically", "com.ss.android.ugc.trill",
        "com.supercell.brawlstars", "com.supercell.clashofclans",
        "com.supercell.clashroyale", "com.supercell.boombeach",
        "com.supercell.hayday", "com.mojang.minecraftedu",
        "com.epicgames.fortnite", "com.epicgames.portal",
    ],
}

ALL_PACKAGES = sorted({p for lst in BLOATWARE.values() for p in lst})
CATEGORIES = list(BLOATWARE.keys())


def pm(args):
    r = subprocess.run(["pm"] + args, capture_output=True, text=True)
    return r.returncode == 0, r.stdout.strip(), r.stderr.strip()


def list_installed():
    ok, out, _ = pm(["list", "packages"])
    return {l.replace("package:", "") for l in out.splitlines()} if ok else set()


def uninstall(pkg):
    ok, out, err = pm(["uninstall", "-k", "--user", "0", pkg])
    return ok, out or err


def disable(pkg):
    ok, out, err = pm(["disable", pkg])
    return ok, out or err


def restore_pkg(pkg):
    ok, out, err = pm(["install-existing", pkg])
    if ok:
        return True, "restored"
    ok, out, err = pm(["enable", pkg])
    if ok:
        return True, "enabled"
    return False, err


def check_termux():
    try:
        subprocess.run(["uname", "-o"], capture_output=True)
    except FileNotFoundError:
        print("[-] This script must run in Termux on Android.")
        sys.exit(1)


def scan():
    print("[*] Scanning installed packages...")
    installed = list_installed()
    found = []
    for pkg in ALL_PACKAGES:
        if pkg in installed:
            for cat, pkgs in BLOATWARE.items():
                if pkg in pkgs:
                    found.append((cat, pkg))
                    break
    print(f"[+] Found {len(found)} bloatware packages installed.")
    by_cat = {}
    for cat, pkg in found:
        by_cat.setdefault(cat, []).append(pkg)
    for cat in CATEGORIES:
        lst = by_cat.get(cat, [])
        if lst:
            print(f"  {cat}: {len(lst)}")
            for p in lst:
                print(f"    - {p}")
    return [p for _, p in found]


def debloat(pkg_list, method="disable"):
    backup = {}
    ok_count = 0
    fail_count = 0
    for pkg in pkg_list:
        if method == "uninstall":
            ok, msg = uninstall(pkg)
        else:
            ok, msg = disable(pkg)
        if ok:
            backup[pkg] = method
            ok_count += 1
        else:
            fail_count += 1
        status = "+" if ok else "-"
        print(f"  [{status}] {pkg} — {msg}")
    BACKUP_FILE.write_text(json.dumps(backup, indent=2))
    print(f"\n[+] Debloted {ok_count}, failed {fail_count}")
    print(f"[*] Backup saved to {BACKUP_FILE}")
    return ok_count


def restore():
    if not BACKUP_FILE.exists():
        print("[-] No backup found at", BACKUP_FILE)
        return
    backup = json.loads(BACKUP_FILE.read_text())
    print(f"[*] Restoring {len(backup)} packages...")
    ok_count = 0
    for pkg in backup:
        ok, msg = restore_pkg(pkg)
        if ok:
            ok_count += 1
        status = "+" if ok else "-"
        print(f"  [{status}] {pkg} — {msg}")
    BACKUP_FILE.unlink()
    print(f"\n[+] Restored {ok_count}")


def save_list(pkg_list, path):
    path = Path(path)
    path.write_text("\n".join(pkg_list))
    print(f"[+] Saved {len(pkg_list)} packages to {path}")


def load_list(path):
    path = Path(path)
    if not path.exists():
        print("[-] File not found:", path)
        return []
    pkgs = [l.strip() for l in path.read_text().splitlines() if l.strip()]
    print(f"[+] Loaded {len(pkgs)} packages from {path}")
    return pkgs


def choose_categories():
    print("\nSelect categories to deblot (space-separated numbers, or 'all'):")
    for i, cat in enumerate(CATEGORIES, 1):
        print(f"  {i:2d}. {cat}")
    choice = input("\n> ").strip().lower()
    if choice == "all":
        return ALL_PACKAGES
    selected = []
    for part in choice.split():
        if part.isdigit():
            idx = int(part) - 1
            if 0 <= idx < len(CATEGORIES):
                selected.extend(BLOATWARE[CATEGORIES[idx]])
    return selected


def interactive():
    print("=" * 50)
    print("  Deblot — Termux Debloat Tool (no root)")
    print("=" * 50)
    installed = list_installed()
    print(f"[*] {len(installed)} packages installed on device")
    pkgs = scan()
    if not pkgs:
        print("\n[*] No known bloatware found. You can add custom lists.")
        return
    print("\nDeblot method:")
    print("  1. Disable (reversible, recommended)")
    print("  2. Uninstall (more aggressive, may need adb restore)")
    method_choice = input("> ").strip()
    method = "uninstall" if method_choice == "2" else "disable"
    debloat(pkgs, method)


def main():
    check_termux()
    if len(sys.argv) < 2:
        interactive()
        return
    cmd = sys.argv[1]
    if cmd == "scan":
        scan()
    elif cmd == "deblot":
        pkgs = sys.argv[2:] if len(sys.argv) > 2 else choose_categories()
        if not pkgs:
            pkgs = scan()
        method = "disable"
        if "--uninstall" in sys.argv:
            method = "uninstall"
        debloat(pkgs, method)
    elif cmd == "restore":
        restore()
    elif cmd == "list":
        print("\n".join(ALL_PACKAGES))
    elif cmd == "save":
        pkgs = choose_categories()
        if pkgs:
            save_list(pkgs, sys.argv[2] if len(sys.argv) > 2 else "deblot_list.txt")
    elif cmd == "load":
        pkgs = load_list(sys.argv[2] if len(sys.argv) > 2 else "deblot_list.txt")
        if pkgs:
            method = "disable"
            if "--uninstall" in sys.argv:
                method = "uninstall"
            debloat(pkgs, method)
    else:
        print(f"Usage: {sys.argv[0]} [scan|deblot|restore|list|save|load]")
        print("  scan              — show installed bloatware")
        print("  deblot [pkgs..]   — disable/uninstall packages")
        print("  restore           — re-enable/reinstall all from backup")
        print("  list              — print all known bloatware packages")
        print("  save <file>       — save selected categories to file")
        print("  load <file>       — disable/uninstall packages from file")
        print("  --uninstall       — use uninstall instead of disable")


if __name__ == "__main__":
    main()
