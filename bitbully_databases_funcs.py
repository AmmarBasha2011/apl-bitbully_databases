"""مولّد تلقائياً — مكتبة bitbully_databases لـ APL.

مكتبة bitbully_databases للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية bitbully_databases، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

BITBULLY_DATABASES_FUNCS = {
    "بيتبولي_داتاباسيس_بيتبولي_داتاباسيس_بيت_بولي_داتاباسيس": "bitbully_databases.bitbully_databases.BitBullyDatabases",
    "بيتبولي_داتاباسيس_بيتبولي_داتاباسيس_بيت_بولي_داتاباسيس_جلب_بوك_حجم": "bitbully_databases.bitbully_databases.BitBullyDatabases.get_book_size",
    "بيتبولي_داتاباسيس_بيتبولي_داتاباسيس_بيت_بولي_داتاباسيس_جلب_بوك_قيمة": "bitbully_databases.bitbully_databases.BitBullyDatabases.get_book_value",
    "بيتبولي_داتاباسيس_بيتبولي_داتاباسيس_بيت_بولي_داتاباسيس_جلب_بوك_ميموري_حجم": "bitbully_databases.bitbully_databases.BitBullyDatabases.get_book_memory_size",
    "بيتبولي_داتاباسيس_بيتبولي_داتاباسيس_بيت_بولي_داتاباسيس_جلب_داتاباس_مسار": "bitbully_databases.bitbully_databases.BitBullyDatabases.get_database_path",
    "بيتبولي_داتاباسيس_بيتبولي_داتاباسيس_بيت_بولي_داتاباسيس_يملك_وين_ديستانسيس": "bitbully_databases.bitbully_databases.BitBullyDatabases.has_win_distances",
}

BITBULLY_DATABASES_CONSTS = {
}

IMPORT_MODULES = ['bitbully_databases', 'bitbully_databases.bitbully_databases']
IMPORT_CHECK = r"(?<![\w.])(?:bitbully_databases)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

BITBULLY_DATABASES_HELP = [
    "# bitbully_databases - مكتبة bitbully_databases للغة APL",
]

_BITBULLY_DATABASES_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _bitbully_databases_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in BITBULLY_DATABASES_CONSTS:
        return BITBULLY_DATABASES_CONSTS[word]
    if word in BITBULLY_DATABASES_FUNCS:
        return BITBULLY_DATABASES_FUNCS[word] + (open_paren or "")
    return match.group(0)


def BITBULLY_DATABASES_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _BITBULLY_DATABASES_TOKEN.sub(_bitbully_databases_replace, text)
