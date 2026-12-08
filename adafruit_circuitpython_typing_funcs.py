"""مولّد تلقائياً — مكتبة adafruit_circuitpython_typing لـ APL.

مكتبة circuitpython_typing للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية circuitpython_typing، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ADAFRUIT_CIRCUITPYTHON_TYPING_FUNCS = {
    "سيركويتبيثون_تيبينج_بلوك_ديفيك": "circuitpython_typing.BlockDevice",
    "سيركويتبيثون_تيبينج_بلوك_ديفيك_ريدبلوكس": "circuitpython_typing.BlockDevice.readblocks",
    "سيركويتبيثون_تيبينج_بلوك_ديفيك_وريتيبلوكس": "circuitpython_typing.BlockDevice.writeblocks",
    "سيركويتبيثون_تيبينج_بوميو_PWM_اوت": "circuitpython_typing.pwmio.PWMOut",
    "سيركويتبيثون_تيبينج_بيت_تدفق": "circuitpython_typing.ByteStream",
    "سيركويتبيثون_تيبينج_بيت_تدفق_اقرأ": "circuitpython_typing.ByteStream.read",
    "سيركويتبيثون_تيبينج_بيت_تدفق_اكتب": "circuitpython_typing.ByteStream.write",
    "سيركويتبيثون_تيبينج_بيل_بيكسيل_اكسيس": "circuitpython_typing.pil.PixelAccess",
    "سيركويتبيثون_تيبينج_بيل_يماج": "circuitpython_typing.pil.Image",
    "سيركويتبيثون_تيبينج_بيل_يماج_جيتبيكسيل": "circuitpython_typing.pil.Image.getpixel",
    "سيركويتبيثون_تيبينج_بيل_يماج_حمّل": "circuitpython_typing.pil.Image.load",
    "سيركويتبيثون_تيبينج_بيل_يماج_دوّر": "circuitpython_typing.pil.Image.rotate",
    "سيركويتبيثون_تيبينج_بيل_يماج_كونفيرت": "circuitpython_typing.pil.Image.convert",
    "سيركويتبيثون_تيبينج_ديفيك_دريفيرس_I_2_C_ديفيك_دريفير": "circuitpython_typing.device_drivers.I2CDeviceDriver",
    "سيركويتبيثون_تيبينج_ديفيك_دريفيرس_SPI_ديفيك_دريفير": "circuitpython_typing.device_drivers.SPIDeviceDriver",
    "سيركويتبيثون_تيبينج_سوكيت_ستاندارد_بيثون_سوكيت_نوع": "circuitpython_typing.socket.StandardPythonSocketType",
    "سيركويتبيثون_تيبينج_سوكيت_ستاندارد_بيثون_سوكيت_نوع_كونيكت": "circuitpython_typing.socket.StandardPythonSocketType.connect",
    "سيركويتبيثون_تيبينج_سوكيت_سوبورتس_ريكف_ويث_أعلام": "circuitpython_typing.socket.SupportsRecvWithFlags",
    "سيركويتبيثون_تيبينج_سوكيت_سوبورتس_ريكف_ويث_أعلام_ريكف": "circuitpython_typing.socket.SupportsRecvWithFlags.recv",
    "سيركويتبيثون_تيبينج_سوكيت_سوبورتس_ريكف_ينتو": "circuitpython_typing.socket.SupportsRecvInto",
    "سيركويتبيثون_تيبينج_سوكيت_سوبورتس_ريكف_ينتو_ريكف_ينتو": "circuitpython_typing.socket.SupportsRecvInto.recv_into",
    "سيركويتبيثون_تيبينج_سوكيت_سيركويت_بيثون_سوكيت_نوع": "circuitpython_typing.socket.CircuitPythonSocketType",
    "سيركويتبيثون_تيبينج_سوكيت_كومون_سوكيت_نوع": "circuitpython_typing.socket.CommonSocketType",
    "سيركويتبيثون_تيبينج_سوكيت_كومون_سوكيت_نوع_أغلق": "circuitpython_typing.socket.CommonSocketType.close",
    "سيركويتبيثون_تيبينج_سوكيت_كومون_سوكيت_نوع_سيتيمياوت": "circuitpython_typing.socket.CommonSocketType.settimeout",
    "سيركويتبيثون_تيبينج_سوكيت_كومون_سوكيت_نوع_سيند": "circuitpython_typing.socket.CommonSocketType.send",
    "سيركويتبيثون_تيبينج_سوكيت_كومون_سيركويت_بيثون_سوكيت_نوع": "circuitpython_typing.socket.CommonCircuitPythonSocketType",
    "سيركويتبيثون_تيبينج_سوكيت_كومون_سيركويت_بيثون_سوكيت_نوع_كونيكت": "circuitpython_typing.socket.CommonCircuitPythonSocketType.connect",
    "سيركويتبيثون_تيبينج_سوكيت_ليجاسي_سيركويت_بيثون_سوكيت_نوع": "circuitpython_typing.socket.LegacyCircuitPythonSocketType",
    "سيركويتبيثون_تيبينج_سوكيت_ليجاسي_سيركويت_بيثون_سوكيت_نوع_ريكف": "circuitpython_typing.socket.LegacyCircuitPythonSocketType.recv",
    "سيركويتبيثون_تيبينج_سوكيت_ينتيرفاك_نوع": "circuitpython_typing.socket.InterfaceType",
    "سيركويتبيثون_تيبينج_كاميرا_كاميرا_سينسور": "circuitpython_typing.camera.CameraSensor",
    "سيركويتبيثون_تيبينج_ليد_فيل_باسيد_LED": "circuitpython_typing.led.FillBasedLED",
    "سيركويتبيثون_تيبينج_ليد_فيل_باسيد_LED_فيل": "circuitpython_typing.led.FillBasedLED.fill",
    "سيركويتبيثون_تيبينج_ليد_كولور_باسيد_LED": "circuitpython_typing.led.ColorBasedLED",
    "سيركويتبيثون_تيبينج_ليد_كولور_باسيد_LED_كولور": "circuitpython_typing.led.ColorBasedLED.color",
    "سيركويتبيثون_تيبينج_هتب_HTTP_بروتوكول": "circuitpython_typing.http.HTTPProtocol",
    "سيركويتبيثون_تيبينج_هتب_HTTP_بروتوكول_احذف": "circuitpython_typing.http.HTTPProtocol.delete",
    "سيركويتبيثون_تيبينج_هتب_HTTP_بروتوكول_باتش": "circuitpython_typing.http.HTTPProtocol.patch",
    "سيركويتبيثون_تيبينج_هتب_HTTP_بروتوكول_بوت": "circuitpython_typing.http.HTTPProtocol.put",
    "سيركويتبيثون_تيبينج_هتب_HTTP_بروتوكول_بوست": "circuitpython_typing.http.HTTPProtocol.post",
    "سيركويتبيثون_تيبينج_هتب_HTTP_بروتوكول_جلب": "circuitpython_typing.http.HTTPProtocol.get",
    "سيركويتبيثون_تيبينج_يو_RO_قيمة_IO": "circuitpython_typing.io.ROValueIO",
    "سيركويتبيثون_تيبينج_يو_قيمة_IO": "circuitpython_typing.io.ValueIO",
}

ADAFRUIT_CIRCUITPYTHON_TYPING_CONSTS = {
    "سيركويتبيثون_تيبينج_TYPE_تشيكينج": "circuitpython_typing.TYPE_CHECKING",
    "سيركويتبيثون_تيبينج_كاميرا_TYPE_تشيكينج": "circuitpython_typing.camera.TYPE_CHECKING",
}

IMPORT_MODULES = ['circuitpython_typing', 'circuitpython_typing.camera', 'circuitpython_typing.device_drivers', 'circuitpython_typing.http', 'circuitpython_typing.io', 'circuitpython_typing.led', 'circuitpython_typing.pil', 'circuitpython_typing.pwmio', 'circuitpython_typing.socket']
IMPORT_CHECK = r"(?<![\w.])(?:circuitpython_typing)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ADAFRUIT_CIRCUITPYTHON_TYPING_HELP = [
    "# adafruit_circuitpython_typing - مكتبة circuitpython_typing للغة APL",
]

_ADAFRUIT_CIRCUITPYTHON_TYPING_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _adafruit_circuitpython_typing_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ADAFRUIT_CIRCUITPYTHON_TYPING_CONSTS:
        return ADAFRUIT_CIRCUITPYTHON_TYPING_CONSTS[word]
    if word in ADAFRUIT_CIRCUITPYTHON_TYPING_FUNCS:
        return ADAFRUIT_CIRCUITPYTHON_TYPING_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ADAFRUIT_CIRCUITPYTHON_TYPING_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ADAFRUIT_CIRCUITPYTHON_TYPING_TOKEN.sub(_adafruit_circuitpython_typing_replace, text)
