"""مولّد تلقائياً — مكتبة html_testrunner لـ APL.

مكتبة HtmlTestRunner للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية HtmlTestRunner، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

HTML_TESTRUNNER_FUNCS = {
    "هتمل_تيست_رونير_رونير_HTML_تيست_رونير": "HtmlTestRunner.runner.HTMLTestRunner",
    "هتمل_تيست_رونير_رونير_HTML_تيست_رونير_شغّل": "HtmlTestRunner.runner.HTMLTestRunner.run",
    "هتمل_تيست_رونير_نتيجة_تيستكاس_اسم": "HtmlTestRunner.result.testcase_name",
    "هتمل_تيست_رونير_نتيجة_حمّل_تيمبلات": "HtmlTestRunner.result.load_template",
    "هتمل_تيست_رونير_نتيجة_ريندير_هتمل": "HtmlTestRunner.result.render_html",
    "هتمل_تيست_رونير_نتيجة_ستريب_مودول_ناميس": "HtmlTestRunner.result.strip_module_names",
    "هتمل_تيست_رونير_نتيجة_هتمل_تيست_نتيجة": "HtmlTestRunner.result.HtmlTestResult",
    "هتمل_تيست_رونير_نتيجة_هتمل_تيست_نتيجة_أضف_خطأ": "HtmlTestRunner.result.HtmlTestResult.addError",
    "هتمل_تيست_رونير_نتيجة_هتمل_تيست_نتيجة_أضف_سكيب": "HtmlTestRunner.result.HtmlTestResult.addSkip",
    "هتمل_تيست_رونير_نتيجة_هتمل_تيست_نتيجة_أضف_سوب_تيست": "HtmlTestRunner.result.HtmlTestResult.addSubTest",
    "هتمل_تيست_رونير_نتيجة_هتمل_تيست_نتيجة_أضف_سوكسيس": "HtmlTestRunner.result.HtmlTestResult.addSuccess",
    "هتمل_تيست_رونير_نتيجة_هتمل_تيست_نتيجة_أضف_فيلور": "HtmlTestRunner.result.HtmlTestResult.addFailure",
    "هتمل_تيست_رونير_نتيجة_هتمل_تيست_نتيجة_إيقاف_تيست": "HtmlTestRunner.result.HtmlTestResult.stopTest",
    "هتمل_تيست_رونير_نتيجة_هتمل_تيست_نتيجة_بدء_تيست": "HtmlTestRunner.result.HtmlTestResult.startTest",
    "هتمل_تيست_رونير_نتيجة_هتمل_تيست_نتيجة_برينت_خطأ_قائمة": "HtmlTestRunner.result.HtmlTestResult.printErrorList",
    "هتمل_تيست_رونير_نتيجة_هتمل_تيست_نتيجة_جلب_ديسكريبتيون": "HtmlTestRunner.result.HtmlTestResult.getDescription",
    "هتمل_تيست_رونير_نتيجة_هتمل_تيست_نتيجة_جلب_ريسولتس_سوماري": "HtmlTestRunner.result.HtmlTestResult.get_results_summary",
    "هتمل_تيست_رونير_نتيجة_هتمل_تيست_نتيجة_جينيرات_ريبورتس": "HtmlTestRunner.result.HtmlTestResult.generate_reports",
    "هتمل_تيست_رونير_نتيجة_هتمل_تيست_نتيجة_جينيرات_ملف": "HtmlTestRunner.result.HtmlTestResult.generate_file",
}

HTML_TESTRUNNER_CONSTS = {
    "هتمل_تيست_رونير_رونير_UTF8": "HtmlTestRunner.runner.UTF8",
    "هتمل_تيست_رونير_نتيجة_افتراضي_تيمبلات": "HtmlTestRunner.result.DEFAULT_TEMPLATE",
}

IMPORT_MODULES = ['HtmlTestRunner', 'HtmlTestRunner.result', 'HtmlTestRunner.runner']
IMPORT_CHECK = r"(?<![\w.])(?:HtmlTestRunner)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

HTML_TESTRUNNER_HELP = [
    "# html_testrunner - مكتبة HtmlTestRunner للغة APL",
]

_HTML_TESTRUNNER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _html_testrunner_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in HTML_TESTRUNNER_CONSTS:
        return HTML_TESTRUNNER_CONSTS[word]
    if word in HTML_TESTRUNNER_FUNCS:
        return HTML_TESTRUNNER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def HTML_TESTRUNNER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _HTML_TESTRUNNER_TOKEN.sub(_html_testrunner_replace, text)
