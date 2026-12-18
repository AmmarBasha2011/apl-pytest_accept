"""مولّد تلقائياً — مكتبة pytest_accept لـ APL.

مكتبة pytest_accept للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pytest_accept، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYTEST_ACCEPT_FUNCS = {
    "بايتست_أكسيبت_X_ديست_هوكس": "pytest_accept.XDistHooks",
    "بايتست_أكسيبت_X_ديست_هوكس_بيتيست_تيستنوديدون": "pytest_accept.XDistHooks.pytest_testnodedown",
    "بايتست_أكسيبت_اسيرت_بلوجين_بيتيست_اسيرتريبر_كومبار": "pytest_accept.assert_plugin.pytest_assertrepr_compare",
    "بايتست_أكسيبت_اسيرت_بلوجين_بيتيست_سيسيونستارت": "pytest_accept.assert_plugin.pytest_sessionstart",
    "بايتست_أكسيبت_اسيرت_تشانج": "pytest_accept.AssertChange",
    "بايتست_أكسيبت_اسيرت_تشانج_إلى_قاموس": "pytest_accept.AssertChange.to_dict",
    "بايتست_أكسيبت_اسيرت_تشانج_فروم_قاموس": "pytest_accept.AssertChange.from_dict",
    "بايتست_أكسيبت_بيتيست_سيسيونفينيش": "pytest_accept.pytest_sessionfinish",
    "بايتست_أكسيبت_بيتيست_كونفيجور": "pytest_accept.pytest_configure",
    "بايتست_أكسيبت_تشانج": "pytest_accept.Change",
    "بايتست_أكسيبت_تشانج_إلى_قاموس": "pytest_accept.Change.to_dict",
    "بايتست_أكسيبت_تشانج_فروم_قاموس": "pytest_accept.Change.from_dict",
    "بايتست_أكسيبت_دوكتيست_بلوجين_بيتيست_ادوبتيون": "pytest_accept.doctest_plugin.pytest_addoption",
    "بايتست_أكسيبت_دوكتيست_بلوجين_بيتيست_رونتيست_ماكيريبورت": "pytest_accept.doctest_plugin.pytest_runtest_makereport",
    "بايتست_أكسيبت_دوكتيست_بلوجين_بيتيست_كوليكت_ملف": "pytest_accept.doctest_plugin.pytest_collect_file",
    "بايتست_أكسيبت_دوكتيست_بلوجين_بيتيست_كونفيجور": "pytest_accept.doctest_plugin.pytest_configure",
    "بايتست_أكسيبت_دوكتيست_تشانج": "pytest_accept.DoctestChange",
    "بايتست_أكسيبت_دوكتيست_تشانج_إلى_قاموس": "pytest_accept.DoctestChange.to_dict",
    "بايتست_أكسيبت_دوكتيست_تشانج_فروم_قاموس": "pytest_accept.DoctestChange.from_dict",
    "بايتست_أكسيبت_كومون_اتوميك_اكتب": "pytest_accept.common.atomic_write",
    "بايتست_أكسيبت_كومون_تراك_ملف_هاش": "pytest_accept.common.track_file_hash",
    "بايتست_أكسيبت_كومون_جلب_تارجيت_مسار": "pytest_accept.common.get_target_path",
    "بايتست_أكسيبت_كومون_هل_اكسيبت_نمط": "pytest_accept.common.is_accept_mode",
    "بايتست_أكسيبت_كومون_يملك_ملف_تشانجيد": "pytest_accept.common.has_file_changed",
}

PYTEST_ACCEPT_CONSTS = {
    "بايتست_أكسيبت_XDIST_FILE_تشانجيس_KEY": "pytest_accept.XDIST_FILE_CHANGES_KEY",
    "بايتست_أكسيبت_XDIST_FILE_هاشيس_KEY": "pytest_accept.XDIST_FILE_HASHES_KEY",
}

IMPORT_MODULES = ['pytest_accept', 'pytest_accept.assert_plugin', 'pytest_accept.common', 'pytest_accept.doctest_plugin']
IMPORT_CHECK = r"(?<![\w.])(?:pytest_accept)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYTEST_ACCEPT_HELP = [
    "# pytest_accept - مكتبة pytest_accept للغة APL",
]

_PYTEST_ACCEPT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pytest_accept_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYTEST_ACCEPT_CONSTS:
        return PYTEST_ACCEPT_CONSTS[word]
    if word in PYTEST_ACCEPT_FUNCS:
        return PYTEST_ACCEPT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYTEST_ACCEPT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYTEST_ACCEPT_TOKEN.sub(_pytest_accept_replace, text)
