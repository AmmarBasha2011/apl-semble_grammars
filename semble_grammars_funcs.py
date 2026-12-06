"""مولّد تلقائياً — مكتبة semble_grammars لـ APL.

مكتبة semble_grammars للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية semble_grammars، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SEMBLE_GRAMMARS_FUNCS = {
    "سيمبل_جرامارس_ذاكرة_مؤقتة_ذاكرة_مؤقتة_دير": "semble_grammars.cache.cache_dir",
    "سيمبل_جرامارس_ذاكرة_مؤقتة_يكستراكت_اتوميك": "semble_grammars.cache.extract_atomic",
    "سيمبل_جرامارس_لودير_افيلابل_لانجواجيس": "semble_grammars.loader.available_languages",
    "سيمبل_جرامارس_لودير_جلب_بارسير": "semble_grammars.loader.get_parser",
    "سيمبل_جرامارس_يكسيبتيونس_جرامار_حمّل_خطأ": "semble_grammars.exceptions.GrammarLoadError",
    "سيمبل_جرامارس_يكسيبتيونس_لانجواج_نوت_فاوند_خطأ": "semble_grammars.exceptions.LanguageNotFoundError",
    "سيمبل_جرامارس_يكسيبتيونس_ونسوبورتيد_بلاتفورم_خطأ": "semble_grammars.exceptions.UnsupportedPlatformError",
}

SEMBLE_GRAMMARS_CONSTS = {
}

IMPORT_MODULES = ['semble_grammars', 'semble_grammars.cache', 'semble_grammars.exceptions', 'semble_grammars.loader']
IMPORT_CHECK = r"(?<![\w.])(?:semble_grammars)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SEMBLE_GRAMMARS_HELP = [
    "# semble_grammars - مكتبة semble_grammars للغة APL",
]

_SEMBLE_GRAMMARS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _semble_grammars_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SEMBLE_GRAMMARS_CONSTS:
        return SEMBLE_GRAMMARS_CONSTS[word]
    if word in SEMBLE_GRAMMARS_FUNCS:
        return SEMBLE_GRAMMARS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SEMBLE_GRAMMARS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SEMBLE_GRAMMARS_TOKEN.sub(_semble_grammars_replace, text)
