"""مولّد تلقائياً — مكتبة krakenex لـ APL.

مكتبة krakenex للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية krakenex، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

KRAKENEX_FUNCS = {
    "كراكينيكس_ابي_API": "krakenex.api.API",
    "كراكينيكس_ابي_API_أغلق": "krakenex.api.API.close",
    "كراكينيكس_ابي_API_جسون_خيارات": "krakenex.api.API.json_options",
    "كراكينيكس_ابي_API_حمّل_مفتاح": "krakenex.api.API.load_key",
    "كراكينيكس_ابي_API_كويري_بريفات": "krakenex.api.API.query_private",
    "كراكينيكس_ابي_API_كويري_بوبليك": "krakenex.api.API.query_public",
}

KRAKENEX_CONSTS = {
}

IMPORT_MODULES = ['krakenex', 'krakenex.api']
IMPORT_CHECK = r"(?<![\w.])(?:krakenex)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

KRAKENEX_HELP = [
    "# krakenex - مكتبة krakenex للغة APL",
]

_KRAKENEX_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _krakenex_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in KRAKENEX_CONSTS:
        return KRAKENEX_CONSTS[word]
    if word in KRAKENEX_FUNCS:
        return KRAKENEX_FUNCS[word] + (open_paren or "")
    return match.group(0)


def KRAKENEX_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _KRAKENEX_TOKEN.sub(_krakenex_replace, text)
