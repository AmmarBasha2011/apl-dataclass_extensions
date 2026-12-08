"""مولّد تلقائياً — مكتبة dataclass_extensions لـ APL.

مكتبة dataclass_extensions للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية dataclass_extensions، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

DATACLASS_EXTENSIONS_FUNCS = {
    "داتاكلاس_يكستينسيونس_أنواع_داتاكلاس": "dataclass_extensions.types.Dataclass",
    "داتاكلاس_يكستينسيونس_ريجيسترابل_ريجيسترابل": "dataclass_extensions.registrable.Registrable",
    "داتاكلاس_يكستينسيونس_ريجيسترابل_ريجيسترابل_جلب_افتراضي": "dataclass_extensions.registrable.Registrable.get_default",
    "داتاكلاس_يكستينسيونس_ريجيسترابل_ريجيسترابل_جلب_ريجيستيريد_اسم": "dataclass_extensions.registrable.Registrable.get_registered_name",
    "داتاكلاس_يكستينسيونس_ريجيسترابل_ريجيسترابل_جلب_ريجيستيريد_كلاس": "dataclass_extensions.registrable.Registrable.get_registered_class",
    "داتاكلاس_يكستينسيونس_ريجيسترابل_ريجيسترابل_جلب_ريجيستيريد_ناميس": "dataclass_extensions.registrable.Registrable.get_registered_names",
    "داتاكلاس_يكستينسيونس_ريجيسترابل_ريجيسترابل_ريجيستير": "dataclass_extensions.registrable.Registrable.register",
}

DATACLASS_EXTENSIONS_CONSTS = {
    "داتاكلاس_يكستينسيونس_فيرسيون_فيرسيون": "dataclass_extensions.version.VERSION",
}

IMPORT_MODULES = ['dataclass_extensions', 'dataclass_extensions.decode', 'dataclass_extensions.encode', 'dataclass_extensions.merge', 'dataclass_extensions.registrable', 'dataclass_extensions.types', 'dataclass_extensions.version']
IMPORT_CHECK = r"(?<![\w.])(?:dataclass_extensions)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

DATACLASS_EXTENSIONS_HELP = [
    "# dataclass_extensions - مكتبة dataclass_extensions للغة APL",
]

_DATACLASS_EXTENSIONS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _dataclass_extensions_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in DATACLASS_EXTENSIONS_CONSTS:
        return DATACLASS_EXTENSIONS_CONSTS[word]
    if word in DATACLASS_EXTENSIONS_FUNCS:
        return DATACLASS_EXTENSIONS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def DATACLASS_EXTENSIONS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _DATACLASS_EXTENSIONS_TOKEN.sub(_dataclass_extensions_replace, text)
