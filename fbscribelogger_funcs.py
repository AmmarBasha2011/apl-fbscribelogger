"""مولّد تلقائياً — مكتبة fbscribelogger لـ APL.

مكتبة fbscribelogger للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية fbscribelogger، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

FBSCRIBELOGGER_FUNCS = {
    "فبسكريبيلوجير_فب_سكريب_لوجير": "fbscribelogger.FbScribeLogger",
    "فبسكريبيلوجير_فب_سكريب_لوجير_إيقاف": "fbscribelogger.FbScribeLogger.stop",
    "فبسكريبيلوجير_فب_سكريب_لوجير_بدء": "fbscribelogger.FbScribeLogger.start",
    "فبسكريبيلوجير_فب_سكريب_لوجير_سجل": "fbscribelogger.FbScribeLogger.log",
    "فبسكريبيلوجير_لوجير_إعداد": "fbscribelogger.LoggerConfig",
    "فبسكريبيلوجير_ماك_سكريب_لوجير": "fbscribelogger.make_scribe_logger",
}

FBSCRIBELOGGER_CONSTS = {
}

IMPORT_MODULES = ['fbscribelogger']
IMPORT_CHECK = r"(?<![\w.])(?:fbscribelogger)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

FBSCRIBELOGGER_HELP = [
    "# fbscribelogger - مكتبة fbscribelogger للغة APL",
]

_FBSCRIBELOGGER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _fbscribelogger_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in FBSCRIBELOGGER_CONSTS:
        return FBSCRIBELOGGER_CONSTS[word]
    if word in FBSCRIBELOGGER_FUNCS:
        return FBSCRIBELOGGER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def FBSCRIBELOGGER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _FBSCRIBELOGGER_TOKEN.sub(_fbscribelogger_replace, text)
