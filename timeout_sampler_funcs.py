"""مولّد تلقائياً — مكتبة timeout_sampler لـ APL.

مكتبة timeout_sampler للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية timeout_sampler، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

TIMEOUT_SAMPLER_FUNCS = {
    "مهلة_سامبلير_إعادة_محاولة": "timeout_sampler.retry",
    "مهلة_سامبلير_مهلة_سامبلير": "timeout_sampler.TimeoutSampler",
    "مهلة_سامبلير_مهلة_منتهي_خطأ": "timeout_sampler.TimeoutExpiredError",
    "مهلة_سامبلير_مهلة_واتش": "timeout_sampler.TimeoutWatch",
    "مهلة_سامبلير_مهلة_واتش_ريمينينج_وقت": "timeout_sampler.TimeoutWatch.remaining_time",
}

TIMEOUT_SAMPLER_CONSTS = {
}

IMPORT_MODULES = ['timeout_sampler']
IMPORT_CHECK = r"(?<![\w.])(?:timeout_sampler)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

TIMEOUT_SAMPLER_HELP = [
    "# timeout_sampler - مكتبة timeout_sampler للغة APL",
]

_TIMEOUT_SAMPLER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _timeout_sampler_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in TIMEOUT_SAMPLER_CONSTS:
        return TIMEOUT_SAMPLER_CONSTS[word]
    if word in TIMEOUT_SAMPLER_FUNCS:
        return TIMEOUT_SAMPLER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def TIMEOUT_SAMPLER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _TIMEOUT_SAMPLER_TOKEN.sub(_timeout_sampler_replace, text)
