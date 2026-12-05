"""مولّد تلقائياً — مكتبة apiclient لـ APL.

مكتبة apiclient للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية apiclient، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

APICLIENT_FUNCS = {
    "ابيكلينت_أساس_API_كلينت": "apiclient.base.APIClient",
    "ابيكلينت_أساس_API_كلينت_استدعاء": "apiclient.base.APIClient.call",
    "ابيكلينت_أساس_API_كلينت_شاريد_سيكريت": "apiclient.base.APIClient_SharedSecret",
    "ابيكلينت_راتيليميتير_معدل_ليميتير": "apiclient.ratelimiter.RateLimiter",
    "ابيكلينت_راتيليميتير_معدل_ليميتير_اكوير": "apiclient.ratelimiter.RateLimiter.acquire",
    "ابيكلينت_راتيليميتير_معدل_يكسيديد_خطأ": "apiclient.ratelimiter.RateExceededError",
}

APICLIENT_CONSTS = {
    "ابيكلينت_أساس_API_كلينت_BASE_URL": "apiclient.base.APIClient.BASE_URL",
    "ابيكلينت_أساس_API_كلينت_شاريد_سيكريت_API_KEY_PARAM": "apiclient.base.APIClient_SharedSecret.API_KEY_PARAM",
}

IMPORT_MODULES = ['apiclient', 'apiclient.base', 'apiclient.ratelimiter']
IMPORT_CHECK = r"(?<![\w.])(?:apiclient)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

APICLIENT_HELP = [
    "# apiclient - مكتبة apiclient للغة APL",
]

_APICLIENT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _apiclient_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in APICLIENT_CONSTS:
        return APICLIENT_CONSTS[word]
    if word in APICLIENT_FUNCS:
        return APICLIENT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def APICLIENT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _APICLIENT_TOKEN.sub(_apiclient_replace, text)
