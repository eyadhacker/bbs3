#!/data/data/com.termux/files/usr/bin/python3

"""
Deblot — Termux debloat + turbo tool (no root)
Disables/uninstalls bloatware & tweaks system settings for max performance.
"""

import subprocess, sys, json, os, readline, shutil, time
from pathlib import Path

BACKUP_FILE = Path.home() / ".deblot_backup.json"
TURBO_FILE = Path.home() / ".deblot_turbo_backup.json"

BLOATWARE = {
    "facebook": [
        "com.facebook.katana", "com.facebook.orca", "com.facebook.mlite",
        "com.facebook.lite", "com.facebook.manager", "com.facebook.system",
        "com.facebook.appmanager", "com.facebook.services",
        "com.facebook.work", "com.facebook.workchat",
        "com.facebook.pages.app", "com.facebook.adsmanager",
        "com.facebook.stella", "com.facebook.stella_debug",
    ],
    "google": [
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
        "com.google.android.apps.wellbeing", "com.google.android.apps.podcasts",
        "com.google.android.apps.wearable.maestro", "com.google.android.apps.dreamliner",
        "com.google.android.apps.chromecast.app", "com.google.android.apps.authenticator2",
        "com.google.android.apps.accessibility.voiceaccess",
        "com.google.android.apps.camera", "com.google.android.apps.plus",
        "com.google.android.apps.translate", "com.google.android.apps.dashclock",
        "com.google.android.googlequicksearchbox", "com.google.android.tts",
        "com.google.android.marvin.talkback", "com.google.android.setupwizard",
        "com.google.android.partnersetup", "com.google.android.onetimeinitializer",
        "com.google.android.configupdater", "com.google.android.syncadapters.contacts",
        "com.google.android.syncadapters.calendar",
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
        "com.samsung.android.wifi", "com.samsung.android.wfd",
        "com.samsung.android.bluetooth", "com.samsung.android.nfc",
        "com.samsung.android.allshare", "com.samsung.android.smartface",
        "com.samsung.android.app.watchmanagerstub",
        "com.samsung.android.stickercenter", "com.samsung.android.tapack",
        "com.samsung.android.unifiedprofile", "com.samsung.android.visualeffect",
        "com.samsung.android.widgetapp", "com.samsung.android.weather",
        "com.sec.android.daemonapp", "com.sec.android.app.samsungapps",
        "com.sec.android.app.wlantest", "com.sec.android.app.bluetoothtest",
        "com.sec.android.app.setupwizard", "com.sec.android.easyMover",
        "com.sec.android.mimage.photoretouching", "com.sec.android.sidesync30",
        "com.sec.android.widgetapp", "com.samsung.knox.securefolder",
        "com.samsung.android.rubin.app", "com.samsung.android.shortcutbackupservice",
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
        "com.miui.touchassistant", "com.miui.voiceassist",
        "com.miui.virtualbattery", "com.miui.vpn",
        "com.miui.wallpaper", "com.miui.wallpaper.earth",
        "com.miui.wallpaper.particle", "com.miui.wps",
        "com.xiaomi.accounts", "com.xiaomi.accountsdk",
        "com.xiaomi.activate", "com.xiaomi.aiasst.service",
        "com.xiaomi.antivirus", "com.xiaomi.audio",
        "com.xiaomi.bspd", "com.xiaomi.calendar",
        "com.xiaomi.carlink", "com.xiaomi.cdp",
        "com.xiaomi.cma", "com.xiaomi.connect",
        "com.xiaomi.discover", "com.xiaomi.drivemode",
        "com.xiaomi.duo", "com.xiaomi.finddevice",
        "com.xiaomi.gameengine", "com.xiaomi.glgm",
        "com.xiaomi.guardprovider", "com.xiaomi.joyose",
        "com.xiaomi.location", "com.xiaomi.mi_connect_service",
        "com.xiaomi.micloud", "com.xiaomi.midrop",
        "com.xiaomi.migameservice", "com.xiaomi.miplay",
        "com.xiaomi.mirror", "com.xiaomi.oem",
        "com.xiaomi.packageinstaller", "com.xiaomi.payment",
        "com.xiaomi.powersavvy", "com.xiaomi.privacypolicy",
        "com.xiaomi.providers.omc", "com.xiaomi.qzone",
        "com.xiaomi.safecenter", "com.xiaomi.screenshot",
        "com.xiaomi.shop", "com.xiaomi.simactivation",
        "com.xiaomi.smarthome", "com.xiaomi.sms",
        "com.xiaomi.sns", "com.xiaomi.sound",
        "com.xiaomi.sse", "com.xiaomi.ugd",
        "com.xiaomi.vipaccount", "com.xiaomi.virtualsim",
        "com.xiaomi.wearable", "com.xiaomi.wps.generator",
        "com.xiaomi.xmsf", "com.xiaomi.xmsfkeeper",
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
        "com.huawei.android.livewallpaper", "com.huawei.android.launcher",
        "com.huawei.android.remote", "com.huawei.bluetooth",
        "com.huawei.compass", "com.huawei.contact",
        "com.huawei.dcast", "com.huawei.desktop",
        "com.huawei.dialer", "com.huawei.dmsdp",
        "com.huawei.dts", "com.huawei.email",
        "com.huawei.entertainment", "com.huawei.filemanager",
        "com.huawei.fingerprint", "com.huawei.flashlight",
        "com.huawei.games", "com.huawei.hicard",
        "com.huawei.hidisk", "com.huawei.higeo",
        "com.huawei.hilink", "com.huawei.himovie.overseas",
        "com.huawei.hinote", "com.huawei.hipeople",
        "com.huawei.hireader", "com.huawei.hisuite",
        "com.huawei.hiwatch", "com.huawei.hwapp",
        "com.huawei.hwcloud", "com.huawei.hwdetect",
        "com.huawei.hwdevice", "com.huawei.hwdisplay",
        "com.huawei.hwfeedback", "com.huawei.hwfit",
        "com.huawei.hwforum", "com.huawei.hwgame",
        "com.huawei.hwgeofence", "com.huawei.hwhealth",
        "com.huawei.hwid", "com.huawei.hwintelligence",
        "com.huawei.hwlocation", "com.huawei.hwmaps",
        "com.huawei.hwmusic", "com.huawei.hwnavigation",
        "com.huawei.hwnotepad", "com.huawei.hwpay",
        "com.huawei.hwprint", "com.huawei.hwpush",
        "com.huawei.hwremote", "com.huawei.hwsafe",
        "com.huawei.hwscreencast", "com.huawei.hwsecurity",
        "com.huawei.hwsound", "com.huawei.hwstartup",
        "com.huawei.hwtheme", "com.huawei.hwupdate",
        "com.huawei.hwvault", "com.huawei.hwvideo",
        "com.huawei.hwvoice", "com.huawei.hwweather",
        "com.huawei.hwwebrtc", "com.huawei.hwwifi",
        "com.huawei.id", "com.huawei.instore",
        "com.huawei.intelligent", "com.huawei.iot",
        "com.huawei.launcher", "com.huawei.livewallpaper",
        "com.huawei.location", "com.huawei.magazine",
        "com.huawei.maps", "com.huawei.mas",
        "com.huawei.media", "com.huawei.member",
        "com.huawei.mms", "com.huawei.mobilesafe",
        "com.huawei.movie", "com.huawei.music",
        "com.huawei.myaddress", "com.huawei.nb",
        "com.huawei.ned", "com.huawei.network",
        "com.huawei.notepad", "com.huawei.ota",
        "com.huawei.ow", "com.huawei.payment",
        "com.huawei.phone", "com.huawei.phonefinder",
        "com.huawei.photos", "com.huawei.powergenie",
        "com.huawei.print", "com.huawei.privacymanager",
        "com.huawei.recorder", "com.huawei.remotekey",
        "com.huawei.remotesim", "com.huawei.safecenter",
        "com.huawei.screenrecorder", "com.huawei.search",
        "com.huawei.settings", "com.huawei.sharesdk",
        "com.huawei.signal", "com.huawei.sim",
        "com.huawei.skytone", "com.huawei.smarthome",
        "com.huawei.smartwatch", "com.huawei.sound",
        "com.huawei.speech", "com.huawei.stk",
        "com.huawei.storage", "com.huawei.swipe",
        "com.huawei.synccontact", "com.huawei.system",
        "com.huawei.theme", "com.huawei.tips",
        "com.huawei.touch", "com.huawei.translate",
        "com.huawei.tv", "com.huawei.update",
        "com.huawei.video", "com.huawei.videocall",
        "com.huawei.virtual", "com.huawei.virtualsim",
        "com.huawei.voice", "com.huawei.vr",
        "com.huawei.wallet", "com.huawei.watch",
        "com.huawei.wear", "com.huawei.weather",
        "com.huawei.wifi", "com.huawei.wind",
        "com.huawei.workspace",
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
        "net.oneplus.android.theme", "net.oneplus.android.themestore",
        "net.oneplus.audio", "net.oneplus.browser",
        "net.oneplus.calendar", "net.oneplus.common",
        "net.oneplus.communication", "net.oneplus.data",
        "net.oneplus.deskclock", "net.oneplus.filemanager",
        "net.oneplus.fingerprint", "net.oneplus.flow",
        "net.oneplus.gesture", "net.oneplus.health",
        "net.oneplus.ime", "net.oneplus.keyboard",
        "net.oneplus.lab", "net.oneplus.livewallpaper",
        "net.oneplus.lock", "net.oneplus.mms",
        "net.oneplus.music", "net.oneplus.nfc",
        "net.oneplus.notification", "net.oneplus.oem",
        "net.oneplus.operator", "net.oneplus.ota",
        "net.oneplus.payment", "net.oneplus.phone",
        "net.oneplus.photo", "net.oneplus.power",
        "net.oneplus.radio", "net.oneplus.recorder",
        "net.oneplus.safed", "net.oneplus.security",
        "net.oneplus.settings", "net.oneplus.sim",
        "net.oneplus.snap", "net.oneplus.store",
        "net.oneplus.switch", "net.oneplus.theme",
        "net.oneplus.tool", "net.oneplus.tv",
        "net.oneplus.update", "net.oneplus.usb",
        "net.oneplus.video", "net.oneplus.vpn",
        "net.oneplus.wallet", "net.oneplus.wallpaper",
        "net.oneplus.watch", "net.oneplus.wifi",
        "net.oneplus.zen",
    ],
    "oppo": [
        "com.oppo.launcher", "com.oppo.camera", "com.oppo.music",
        "com.oppo.video", "com.oppo.browser", "com.oppo.calendar",
        "com.oppo.calculator", "com.oppo.clound", "com.oppo.compass",
        "com.oppo.contacts", "com.oppo.dialer", "com.oppo.filemanager",
        "com.oppo.gallery", "com.oppo.gesture", "com.oppo.health",
        "com.oppo.keyboard", "com.oppo.messaging", "com.oppo.nfc",
        "com.oppo.ota", "com.oppo.payment", "com.oppo.radio",
        "com.oppo.record", "com.oppo.safecenter", "com.oppo.screenrecorder",
        "com.oppo.security", "com.oppo.settings", "com.oppo.store",
        "com.oppo.themestore", "com.oppo.voiceassist", "com.oppo.wallet",
        "com.oppo.wallpaper", "com.oppo.weather", "com.oppo.wifi",
        "com.heytap.cloud", "com.heytap.market", "com.heytap.pay",
        "com.heytap.themestore", "com.heytap.browser", "com.heytap.game",
        "com.heytap.health", "com.heytap.music", "com.heytap.video",
        "com.coloros.alarm", "com.coloros.appmanager",
        "com.coloros.backuprestore", "com.coloros.assistantscreen",
        "com.coloros.bootreg", "com.coloros.browser",
        "com.coloros.calculator", "com.coloros.calendar",
        "com.coloros.cloud", "com.coloros.compass",
        "com.coloros.contacts", "com.coloros.fingerprint",
        "com.coloros.floatassistant", "com.coloros.gallery",
        "com.coloros.gamespace", "com.coloros.healthcheck",
        "com.coloros.kit", "com.coloros.lock",
        "com.coloros.logkit", "com.coloros.ocr",
        "com.coloros.operation", "com.coloros.ota",
        "com.coloros.pay", "com.coloros.phonemanage",
        "com.coloros.picture", "com.coloros.recorder",
        "com.coloros.safecenter", "com.coloros.screenrecorder",
        "com.coloros.security", "com.coloros.smartkey",
        "com.coloros.speechassist", "com.coloros.theme",
        "com.coloros.tips", "com.coloros.update",
        "com.coloros.voiceassist", "com.coloros.video",
        "com.coloros.wallet", "com.coloros.weather",
        "com.coloros.widget", "com.coloros.wifi",
    ],
    "vivo": [
        "com.vivo.weather", "com.vivo.video", "com.vivo.music",
        "com.vivo.browser", "com.vivo.calendar", "com.vivo.calculator",
        "com.vivo.cloud", "com.vivo.compass", "com.vivo.contacts",
        "com.vivo.dialer", "com.vivo.filemanager", "com.vivo.gallery",
        "com.vivo.game", "com.vivo.health", "com.vivo.keyboard",
        "com.vivo.launcher", "com.vivo.messaging", "com.vivo.nfc",
        "com.vivo.ota", "com.vivo.payment", "com.vivo.radio",
        "com.vivo.record", "com.vivo.safecenter", "com.vivo.screenrecorder",
        "com.vivo.security", "com.vivo.settings", "com.vivo.store",
        "com.vivo.themestore", "com.vivo.voiceassist", "com.vivo.wallet",
        "com.vivo.wallpaper", "com.vivo.wifi",
        "com.bbk.account", "com.bbk.appstore", "com.bbk.cloud",
        "com.bbk.game", "com.bbk.health", "com.bbk.launcher",
        "com.bbk.music", "com.bbk.pay", "com.bbk.recorder",
        "com.bbk.safecenter", "com.bbk.theme", "com.bbk.video",
        "com.bbk.weather", "com.iqoo.weather", "com.iqoo.video",
        "com.iqoo.music", "com.iqoo.browser", "com.iqoo.calendar",
        "com.iqoo.gallery", "com.iqoo.game", "com.iqoo.health",
        "com.iqoo.launcher", "com.iqoo.safecenter", "com.iqoo.store",
        "com.iqoo.theme", "com.iqoo.voiceassist", "com.iqoo.wallet",
        "com.iqoo.wallpaper",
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
        "com.motorola.battery", "com.motorola.biometrics",
        "com.motorola.bluetooth", "com.motorola.calendar",
        "com.motorola.carrier", "com.motorola.cloud",
        "com.motorola.compass", "com.motorola.data",
        "com.motorola.display", "com.motorola.dock",
        "com.motorola.ehrpd", "com.motorola.fingerprint",
        "com.motorola.gallery", "com.motorola.gesture",
        "com.motorola.health", "com.motorola.input",
        "com.motorola.launcher", "com.motorola.location",
        "com.motorola.lte", "com.motorola.media",
        "com.motorola.messaging", "com.motorola.mla",
        "com.motorola.motogov", "com.motorola.motopro",
        "com.motorola.motorecorder", "com.motorola.motoretail",
        "com.motorola.motosign", "com.motorola.motox",
        "com.motorola.nfc", "com.motorola.notification",
        "com.motorola.one", "com.motorola.p2p",
        "com.motorola.pay", "com.motorola.phone",
        "com.motorola.power", "com.motorola.radio",
        "com.motorola.rcs", "com.motorola.screenrecorder",
        "com.motorola.security", "com.motorola.sim",
        "com.motorola.smart", "com.motorola.sound",
        "com.motorola.stk", "com.motorola.store",
        "com.motorola.support", "com.motorola.switch",
        "com.motorola.sync", "com.motorola.theme",
        "com.motorola.touch", "com.motorola.tty",
        "com.motorola.tutorial", "com.motorola.usb",
        "com.motorola.video", "com.motorola.voice",
        "com.motorola.vpn", "com.motorola.wallet",
        "com.motorola.wallpaper", "com.motorola.watch",
        "com.motorola.wifi", "com.motorola.zen",
    ],
    "lg": [
        "com.lge.launcher", "com.lge.camera", "com.lge.music",
        "com.lge.video", "com.lge.browser", "com.lge.calendar",
        "com.lge.calculator", "com.lge.cloud", "com.lge.compass",
        "com.lge.contacts", "com.lge.dialer", "com.lge.filemanager",
        "com.lge.gallery", "com.lge.health", "com.lge.keyboard",
        "com.lge.messaging", "com.lge.nfc", "com.lge.ota",
        "com.lge.payment", "com.lge.radio", "com.lge.record",
        "com.lge.safecenter", "com.lge.screenrecorder", "com.lge.security",
        "com.lge.settings", "com.lge.store", "com.lge.themestore",
        "com.lge.voiceassist", "com.lge.wallet", "com.lge.wallpaper",
        "com.lge.weather", "com.lge.wifi",
        "com.lge.clock", "com.lge.email", "com.lge.fm",
        "com.lge.game", "com.lge.life", "com.lge.memo",
        "com.lge.msg", "com.lge.notebook", "com.lge.phone",
        "com.lge.quickcover", "com.lge.remote", "com.lge.sign",
        "com.lge.smart", "com.lge.sns", "com.lge.sound",
        "com.lge.sync", "com.lge.tdmb", "com.lge.timer",
        "com.lge.update", "com.lge.videochat",
        "com.lge.window", "com.lge.world",
    ],
    "lenovo": [
        "com.lenovo.launcher", "com.lenovo.camera", "com.lenovo.music",
        "com.lenovo.video", "com.lenovo.browser", "com.lenovo.calendar",
        "com.lenovo.calculator", "com.lenovo.cloud", "com.lenovo.compass",
        "com.lenovo.contacts", "com.lenovo.dialer", "com.lenovo.filemanager",
        "com.lenovo.gallery", "com.lenovo.health", "com.lenovo.keyboard",
        "com.lenovo.messaging", "com.lenovo.nfc", "com.lenovo.ota",
        "com.lenovo.payment", "com.lenovo.radio", "com.lenovo.record",
        "com.lenovo.safecenter", "com.lenovo.screenrecorder",
        "com.lenovo.security", "com.lenovo.settings", "com.lenovo.store",
        "com.lenovo.themestore", "com.lenovo.voiceassist", "com.lenovo.wallet",
        "com.lenovo.wallpaper", "com.lenovo.weather", "com.lenovo.wifi",
        "com.lenovo.ideafriend", "com.lenovo.power", "com.lenovo.game",
        "com.lenovo.ota", "com.lenovo.pcdock", "com.lenovo.print",
        "com.lenovo.scanner", "com.lenovo.share", "com.lenovo.smart",
        "com.lenovo.sns", "com.lenovo.support", "com.lenovo.sync",
        "com.lenovo.update", "com.lenovo.vibe",
    ],
    "amazon": [
        "com.amazon.windowshop", "com.amazon.mShop.android",
        "com.amazon.mShop.android.shopping", "com.amazon.avod",
        "com.amazon.venezia", "com.amazon.kindle",
        "com.amazon.mp3", "com.amazon.clouddrive.photos",
        "com.amazon.photos", "com.amazon.shoptv",
        "com.amazon.alta", "com.amazon.appstream",
        "com.amazon.audio", "com.amazon.authentication",
        "com.amazon.avod.thirdparty", "com.amazon.bueller",
        "com.amazon.bueller.photos", "com.amazon.card",
        "com.amazon.cloud9", "com.amazon.communication",
        "com.amazon.connect", "com.amazon.dcp",
        "com.amazon.device.activities", "com.amazon.device.controllermanager",
        "com.amazon.device.launcher", "com.amazon.device.messaging",
        "com.amazon.device.settings", "com.amazon.device.sync",
        "com.amazon.digital", "com.amazon.dmp",
        "com.amazon.dp", "com.amazon.dynamic",
        "com.amazon.ebook", "com.amazon.ebook.launcher",
        "com.amazon.family", "com.amazon.feedback",
        "com.amazon.fire", "com.amazon.firelauncher",
        "com.amazon.firenail", "com.amazon.freeapp",
        "com.amazon.fsk", "com.amazon.games",
        "com.amazon.goodreads", "com.amazon.h2",
        "com.amazon.identity", "com.amazon.imdb",
        "com.amazon.imp", "com.amazon.insignia",
        "com.amazon.integration", "com.amazon.javelin",
        "com.amazon.kindle.otter", "com.amazon.kindle.otter.settings",
        "com.amazon.kindle.personalization", "com.amazon.kindle.unifiedSearch",
        "com.amazon.kso", "com.amazon.kunlun",
        "com.amazon.launcher", "com.amazon.lm",
        "com.amazon.login", "com.amazon.map",
        "com.amazon.marketplace", "com.amazon.media",
        "com.amazon.messaging", "com.amazon.minimode",
        "com.amazon.mobile", "com.amazon.music",
        "com.amazon.mvp", "com.amazon.narwhal",
        "com.amazon.news", "com.amazon.notification",
        "com.amazon.oauth", "com.amazon.parental",
        "com.amazon.pay", "com.amazon.payment",
        "com.amazon.photos.importer", "com.amazon.platform",
        "com.amazon.portable", "com.amazon.push",
        "com.amazon.quick", "com.amazon.radio",
        "com.amazon.reader", "com.amazon.recess",
        "com.amazon.robot", "com.amazon.sapphire",
        "com.amazon.settings", "com.amazon.share",
        "com.amazon.shop", "com.amazon.skill",
        "com.amazon.social", "com.amazon.speech",
        "com.amazon.sync", "com.amazon.tahoe",
        "com.amazon.tcloud", "com.amazon.tdrive",
        "com.amazon.theme", "com.amazon.tmm",
        "com.amazon.toolbar", "com.amazon.tpm",
        "com.amazon.tutorial", "com.amazon.twin",
        "com.amazon.unified", "com.amazon.usb",
        "com.amazon.video", "com.amazon.vizzini",
        "com.amazon.voice", "com.amazon.weather",
        "com.amazon.web", "com.amazon.wifi",
        "com.amazon.wireless", "com.amazon.z",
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
        "com.att.mobilephone", "com.att.personalcloud",
        "com.att.attlogger", "com.att.diag",
        "com.tmobile.pr.adapt", "com.tmobile.pay",
        "com.tmobile.cloud", "com.tmobile.vvm.application",
        "com.tmobile.tmobile", "com.tmobile.services",
        "com.tmobile.smart", "com.tmobile.help",
        "com.tmobile.speedtest", "com.tmobile.wifi",
        "com.verizon.messages", "com.verizon.mips",
        "com.verizon.mips.services", "com.verizon.rye",
        "com.verizon.vzwapp", "com.verizon.vzmsignature",
        "com.verizon.weather", "com.verizon.authenticator",
        "com.verizon.android.vznavigator", "com.verizon.llkagent",
        "com.verizon.obdiipermissions", "com.verizon.ims",
        "com.verizon.cloud", "com.verizon.email",
        "com.verizon.fios", "com.verizon.location",
        "com.verizon.mobile", "com.verizon.navigation",
        "com.verizon.online", "com.verizon.security",
        "com.verizon.social", "com.verizon.support",
        "com.verizon.sync", "com.verizon.tv",
        "com.verizon.vzw", "com.verizon.wallet",
        "com.verizon.wifi",
        "com.cricket.apps", "com.cricket.mobile",
        "com.cricket.myaccount", "com.cricket.visualvoicemail",
        "com.metropcs.android", "com.metropcs.services",
        "com.metropcs.speedtest", "com.metropcs.metrowifi",
        "com.boost.mobile", "com.boost.myaccount",
        "com.boost.wifi", "com.boost.protect",
        "com.vodafone.myan", "com.vodafone.mym",
        "com.vodafone.selfservice", "com.vodafone.wifi",
        "com.vodafone.account", "com.vodafone.cloud",
        "com.vodafone.assistant", "com.vodafone.entertainment",
        "com.vodafone.health", "com.vodafone.ivvm",
        "com.vodafone.mbb", "com.vodafone.mCare",
        "com.vodafone.money", "com.vodafone.mpay",
        "com.vodafone.mtv", "com.vodafone.music",
        "com.vodafone.myvodafone", "com.vodafone.nfc",
        "com.vodafone.pass", "com.vodafone.secure",
        "com.vodafone.smartpass", "com.vodafone.social",
        "com.vodafone.sync", "com.vodafone.tips",
        "com.vodafone.topeup", "com.vodafone.travel",
        "com.vodafone.tv", "com.vodafone.update",
        "com.vodafone.vfm", "com.vodafone.vvm",
        "com.vodafone.wifi", "com.vodafone.zone",
        "com.telefonica.another", "com.telefonica.assistant",
        "com.telefonica.auth", "com.telefonica.browser",
        "com.telefonica.cloud", "com.telefonica.health",
        "com.telefonica.maps", "com.telefonica.music",
        "com.telefonica.nfc", "com.telefonica.pay",
        "com.telefonica.radio", "com.telefonica.services",
        "com.telefonica.store", "com.telefonica.support",
        "com.telefonica.sync", "com.telefonica.theme",
        "com.telefonica.tips", "com.telefonica.tv",
        "com.telefonica.update", "com.telefonica.video",
        "com.telefonica.vvm", "com.telefonica.wallet",
        "com.telefonica.wifi",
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
        "com.android.apps.maps", "com.android.apps.photos",
        "com.android.apps.tag", "com.android.backupconfirm",
        "com.android.bips", "com.android.bluetooth",
        "com.android.bluetoothmidi", "com.android.browser",
        "com.android.calendar", "com.android.calllogbackup",
        "com.android.cameraproxy", "com.android.captiveportallogin",
        "com.android.carrierconfig", "com.android.cellbroadcast",
        "com.android.certinstaller", "com.android.companiondevicemanager",
        "com.android.contacts", "com.android.deskclock",
        "com.android.dialer", "com.android.documentsui",
        "com.android.dreams.basic", "com.android.egg",
        "com.android.email", "com.android.exchange",
        "com.android.facelock", "com.android.filemanager",
        "com.android.gallery", "com.android.gallery3d",
        "com.android.htmlviewer", "com.android.inputdevices",
        "com.android.inputmethod", "com.android.keyguard",
        "com.android.launcher3", "com.android.magazine",
        "com.android.mediacenter", "com.android.midrive",
        "com.android.mms", "com.android.mms.service",
        "com.android.music", "com.android.musicfx",
        "com.android.nfc", "com.android.note",
        "com.android.pacprocessor", "com.android.phasebeams",
        "com.android.phone", "com.android.photographs",
        "com.android.protips", "com.android.providers.calendar",
        "com.android.providers.contacts", "com.android.providers.downloads",
        "com.android.providers.media", "com.android.providers.settings",
        "com.android.providers.tv", "com.android.providers.userdictionary",
        "com.android.quicksearchbox", "com.android.remote",
        "com.android.safety", "com.android.safetycenter",
        "com.android.sdksetup", "com.android.settings.intelligence",
        "com.android.sharedstoragebackup", "com.android.sim",
        "com.android.smss", "com.android.soundrecorder",
        "com.android.stk", "com.android.systemui.plugin",
        "com.android.theme", "com.android.thememanager",
        "com.android.toner", "com.android.traceur",
        "com.android.video", "com.android.videoeditor",
        "com.android.voicedialer", "com.android.wallpaper.holospiral",
        "com.android.wallpaper.livepicker", "com.android.wallpaperbackup",
        "com.android.wb", "com.android.webview",
        "com.android.wifi.resources", "com.android.wifi",
        "com.android.wp", "com.android.wps",
        "com.android.zone",
        "com.google.android.apps.gcs", "com.google.android.apps.gmm",
        "com.google.android.apps.googlevoice", "com.google.android.apps.mapslite",
        "com.google.android.apps.speech", "com.google.android.apps.unveil",
        "com.dti.bp", "com.dti.deep",
        "com.mediatek.engineermode", "com.mediatek.omacp",
        "com.mediatek.ppl", "com.mediatek.touch",
        "com.mediatek.wifi", "com.mediatek.fm",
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
        "com.king.bubblewitch", "com.king.bubblewitch2",
        "com.king.bubblewitch3", "com.king.candycrush",
        "com.king.diamond", "com.king.farm",
        "com.king.panda", "com.king.paradise",
        "com.king.pet", "com.king.rainbow",
        "com.king.soda", "com.king.star",
        "com.king.wizard", "com.king.world",
        "com.gameloft.android", "com.gameloft.anmp",
        "com.gameloft.asphalt", "com.gameloft.avenger",
        "com.gameloft.demo", "com.gameloft.game",
        "com.gameloft.minion", "com.gameloft.sniper",
        "com.gameloft.spiderman", "com.gameloft.uno",
        "com.ea.game", "com.ea.games",
        "com.ea.needforspeed", "com.ea.simcity",
        "com.ea.sports", "com.ea.tetris",
        "com.ea.thesims", "com.ea.battlefield",
        "com.square.enix", "com.square.nier",
        "com.square.ff", "com.square.dq",
        "com.netmarble", "com.netmarble.fantasy",
        "com.netmarble.game", "com.netmarble.marvel",
        "com.netmarble.naruto", "com.netmarble.seven",
        "com.tencent.ig", "com.tencent.kn",
        "com.tencent.mm", "com.tencent.qq",
        "com.tencent.speed", "com.tencent.tmgp",
        "com.tencent.wetest",
    ],
}

ALL_PACKAGES = sorted({p for lst in BLOATWARE.values() for p in lst})
CATEGORIES = list(BLOATWARE.keys())

# ── Turbo tweaks (safe, no root) ──────────────────────────────────────────

TURBO_TWEAKS = {
    "global": {
        "window_animation_scale": "0.0",
        "transition_animation_scale": "0.0",
        "animator_duration_scale": "0.0",
        "force_gpu_rendering": "1",
        "force_fast_scroll": "1",
        "wifi_scan_always_enabled": "0",
        "wifi_sleep_policy": "2",
        "show_processes": "0",
        "adaptive_battery_management_enabled": "0",
    },
    "system": {
        "screen_off_timeout": "1800000",
        "font_size": "1",
    },
    "secure": {
        "long_press_timeout": "300",
        "multi_press_timeout": "300",
        "screen_shot_mode": "0",
    },
}


def pm(args):
    r = subprocess.run(["pm"] + args, capture_output=True, text=True)
    return r.returncode == 0, r.stdout.strip(), r.stderr.strip()


def settings_cmd(ns, action, key, value=None):
    cmd = ["settings", action, ns, key]
    if value is not None:
        cmd.append(value)
    r = subprocess.run(cmd, capture_output=True, text=True)
    return r.returncode == 0, r.stdout.strip() or r.stderr.strip()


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


# ── Scan / Debloat ────────────────────────────────────────────────────────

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


# ── Turbo ─────────────────────────────────────────────────────────────────

def turbo():
    print("[*] Backing up current settings...")
    backup = {}
    for ns, tweaks in TURBO_TWEAKS.items():
        backup[ns] = {}
        for key in tweaks:
            ok, val = settings_cmd(ns, "get", key)
            backup[ns][key] = val if ok else ""
    TURBO_FILE.write_text(json.dumps(backup, indent=2))

    print("[*] Applying performance tweaks...")
    ok_count = 0
    for ns, tweaks in TURBO_TWEAKS.items():
        for key, val in tweaks.items():
            ok, msg = settings_cmd(ns, "put", key, val)
            if ok:
                ok_count += 1
            status = "+" if ok else "-"
            print(f"  [{status}] {ns} {key} = {val} — {msg}")

    print("\n[*] Clearing cache & trimming memory...")
    subprocess.run(["pm", "trim-caches", "999999999999"],
                   capture_output=True)
    subprocess.run(["cmd", "activity", "idle-maintenance"],
                   capture_output=True)
    print("  [+] Cache trimmed, idle maintenance done")

    print(f"\n[+] Turbo applied! {ok_count} settings tweaked.")
    print("[*] Restart your phone for full effect.")
    print("[*] Run 'deblot.py unturbo' to revert.")


def unturbo():
    if not TURBO_FILE.exists():
        print("[-] No turbo backup found at", TURBO_FILE)
        return
    backup = json.loads(TURBO_FILE.read_text())
    print(f"[*] Restoring {sum(len(v) for v in backup.values())} settings...")
    ok_count = 0
    for ns, keys in backup.items():
        for key, val in keys.items():
            ok, msg = settings_cmd(ns, "put", key, val)
            if ok:
                ok_count += 1
            status = "+" if ok else "-"
            print(f"  [{status}] {ns} {key} = {val} — {msg}")
    TURBO_FILE.unlink()
    print(f"\n[+] Turbo reverted, {ok_count} settings restored.")


# ── File I/O ──────────────────────────────────────────────────────────────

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


# ── Interactive ───────────────────────────────────────────────────────────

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
    print("=" * 55)
    print("  Deblot — Termux Debloat + Turbo Tool (no root)")
    print("=" * 55)
    print("1.  Scan bloatware")
    print("2.  Deblot selected categories")
    print("3.  Restore debloted packages")
    print("4.  TURBO — make phone faster (settings tweaks)")
    print("5.  Unturbo — revert turbo settings")
    print("q.  Quit")
    choice = input("\n> ").strip()
    if choice == "1":
        scan()
    elif choice == "2":
        pkgs = choose_categories()
        if not pkgs:
            pkgs = scan()
        if pkgs:
            print("\nMethod: 1) Disable  2) Uninstall")
            m = input("> ").strip()
            debloat(pkgs, "uninstall" if m == "2" else "disable")
    elif choice == "3":
        restore()
    elif choice == "4":
        turbo()
    elif choice == "5":
        unturbo()


# ── CLI ───────────────────────────────────────────────────────────────────

def main():
    check_termux()
    if len(sys.argv) < 2:
        interactive()
        return
    cmd = sys.argv[1]
    if cmd == "scan":
        scan()
    elif cmd in ("deblot", "debloat"):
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
    elif cmd in ("turbo", "fast", "speed"):
        turbo()
    elif cmd in ("unturbo", "unfast", "revert"):
        unturbo()
    else:
        print(f"Usage: {sys.argv[0]} [scan|deblot|restore|turbo|unturbo|list|save|load]")
        print("  scan              — show installed bloatware")
        print("  deblot [pkgs..]   — disable/uninstall packages")
        print("  restore           — re-enable/reinstall all from backup")
        print("  turbo             — apply performance tweaks (animations off, GPU, etc)")
        print("  unturbo           — revert turbo settings")
        print("  list              — print all known bloatware packages")
        print("  save <file>       — save selected categories to file")
        print("  load <file>       — disable/uninstall packages from file")
        print("  --uninstall       — use uninstall instead of disable")


if __name__ == "__main__":
    main()
