"""مولّد تلقائياً — مكتبة ssb_jordbruk_fagfunksjoner لـ APL.

مكتبة ssb_jordbruk_fagfunksjoner للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية ssb_jordbruk_fagfunksjoner، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SSB_JORDBRUK_FAGFUNKSJONER_FUNCS = {
    "مكتبة_برودوكسجونستيلسكود_برودوكسجونستيلسكود": "ssb_jordbruk_fagfunksjoner.produksjonstilskudd.Produksjonstilskudd",
    "مكتبة_برودوكسجونستيلسكود_برودوكسجونستيلسكود_جلب_كوديس": "ssb_jordbruk_fagfunksjoner.produksjonstilskudd.Produksjonstilskudd.get_codes",
    "مكتبة_برودوكسجونستيلسكود_برودوكسجونستيلسكود_جلب_كوديس_حسب_ميسوريمينت": "ssb_jordbruk_fagfunksjoner.produksjonstilskudd.Produksjonstilskudd.get_codes_by_measurement",
    "مكتبة_برودوكسجونستيلسكود_برودوكسجونسكود": "ssb_jordbruk_fagfunksjoner.produksjonstilskudd.Produksjonskode",
    "مكتبة_برودوكسجونستيلسكود_برودوكسجونسكود_هل_فاليد": "ssb_jordbruk_fagfunksjoner.produksjonstilskudd.Produksjonskode.is_valid",
}

SSB_JORDBRUK_FAGFUNKSJONER_CONSTS = {
}

IMPORT_MODULES = ['ssb_jordbruk_fagfunksjoner', 'ssb_jordbruk_fagfunksjoner.produksjonstilskudd']
IMPORT_CHECK = r"(?<![\w.])(?:ssb_jordbruk_fagfunksjoner)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SSB_JORDBRUK_FAGFUNKSJONER_HELP = [
    "# ssb_jordbruk_fagfunksjoner - مكتبة ssb_jordbruk_fagfunksjoner للغة APL",
]

_SSB_JORDBRUK_FAGFUNKSJONER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _ssb_jordbruk_fagfunksjoner_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SSB_JORDBRUK_FAGFUNKSJONER_CONSTS:
        return SSB_JORDBRUK_FAGFUNKSJONER_CONSTS[word]
    if word in SSB_JORDBRUK_FAGFUNKSJONER_FUNCS:
        return SSB_JORDBRUK_FAGFUNKSJONER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SSB_JORDBRUK_FAGFUNKSJONER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SSB_JORDBRUK_FAGFUNKSJONER_TOKEN.sub(_ssb_jordbruk_fagfunksjoner_replace, text)
