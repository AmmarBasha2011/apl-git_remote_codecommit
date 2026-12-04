"""مولّد تلقائياً — مكتبة git_remote_codecommit لـ APL.

مكتبة git_remote_codecommit للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية git_remote_codecommit، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

GIT_REMOTE_CODECOMMIT_FUNCS = {
    "جيت_ريموت_كوديكوميت_بروفيل_نوت_فاوند": "git_remote_codecommit.ProfileNotFound",
    "جيت_ريموت_كوديكوميت_جيت_ورل": "git_remote_codecommit.git_url",
    "جيت_ريموت_كوديكوميت_خطأ": "git_remote_codecommit.error",
    "جيت_ريموت_كوديكوميت_ريجيون_نوت_افيلابل": "git_remote_codecommit.RegionNotAvailable",
    "جيت_ريموت_كوديكوميت_ريجيون_نوت_فاوند": "git_remote_codecommit.RegionNotFound",
    "جيت_ريموت_كوديكوميت_سيجن": "git_remote_codecommit.sign",
    "جيت_ريموت_كوديكوميت_فورمات_خطأ": "git_remote_codecommit.FormatError",
    "جيت_ريموت_كوديكوميت_كريدينتيالس_نوت_فاوند": "git_remote_codecommit.CredentialsNotFound",
    "جيت_ريموت_كوديكوميت_كونتيكست": "git_remote_codecommit.Context",
    "جيت_ريموت_كوديكوميت_كونتيكست_فروم_ورل": "git_remote_codecommit.Context.from_url",
    "جيت_ريموت_كوديكوميت_مين": "git_remote_codecommit.main",
    "جيت_ريموت_كوديكوميت_ويبسيت_دومين_مابينج": "git_remote_codecommit.website_domain_mapping",
}

GIT_REMOTE_CODECOMMIT_CONSTS = {
}

IMPORT_MODULES = ['git_remote_codecommit']
IMPORT_CHECK = r"(?<![\w.])(?:git_remote_codecommit)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

GIT_REMOTE_CODECOMMIT_HELP = [
    "# git_remote_codecommit - مكتبة git_remote_codecommit للغة APL",
]

_GIT_REMOTE_CODECOMMIT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _git_remote_codecommit_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in GIT_REMOTE_CODECOMMIT_CONSTS:
        return GIT_REMOTE_CODECOMMIT_CONSTS[word]
    if word in GIT_REMOTE_CODECOMMIT_FUNCS:
        return GIT_REMOTE_CODECOMMIT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def GIT_REMOTE_CODECOMMIT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _GIT_REMOTE_CODECOMMIT_TOKEN.sub(_git_remote_codecommit_replace, text)
