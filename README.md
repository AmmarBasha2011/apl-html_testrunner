Last updated: 2026-12-05

# مكتبة html_testrunner للغة APL

مكتبة HtmlTestRunner للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `HtmlTestRunner`.

## التثبيت

```
عمار مكتبة تحميل html_testrunner
```

أو من داخل مشروعك:

```apl
استورد HtmlTestRunner
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `HtmlTestRunner`، فلازم تكون متسطبة:

```
pip install html-testRunner
```

## الكلمات اللي بتضيفها

**21 عنصراً عربياً** (الدوال: 19، الثوابت: 2).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `هتمل_تيست_رونير_رونير_HTML_تيست_رونير` | `HtmlTestRunner.runner.HTMLTestRunner` | دالة |
| `هتمل_تيست_رونير_رونير_HTML_تيست_رونير_شغّل` | `HtmlTestRunner.runner.HTMLTestRunner.run` | دالة |
| `هتمل_تيست_رونير_نتيجة_تيستكاس_اسم` | `HtmlTestRunner.result.testcase_name` | دالة |
| `هتمل_تيست_رونير_نتيجة_حمّل_تيمبلات` | `HtmlTestRunner.result.load_template` | دالة |
| `هتمل_تيست_رونير_نتيجة_ريندير_هتمل` | `HtmlTestRunner.result.render_html` | دالة |
| `هتمل_تيست_رونير_نتيجة_ستريب_مودول_ناميس` | `HtmlTestRunner.result.strip_module_names` | دالة |
| `هتمل_تيست_رونير_نتيجة_هتمل_تيست_نتيجة` | `HtmlTestRunner.result.HtmlTestResult` | دالة |
| `هتمل_تيست_رونير_نتيجة_هتمل_تيست_نتيجة_أضف_خطأ` | `HtmlTestRunner.result.HtmlTestResult.addError` | دالة |
| `هتمل_تيست_رونير_نتيجة_هتمل_تيست_نتيجة_أضف_سكيب` | `HtmlTestRunner.result.HtmlTestResult.addSkip` | دالة |
| `هتمل_تيست_رونير_نتيجة_هتمل_تيست_نتيجة_أضف_سوب_تيست` | `HtmlTestRunner.result.HtmlTestResult.addSubTest` | دالة |
| `هتمل_تيست_رونير_نتيجة_هتمل_تيست_نتيجة_أضف_سوكسيس` | `HtmlTestRunner.result.HtmlTestResult.addSuccess` | دالة |
| `هتمل_تيست_رونير_نتيجة_هتمل_تيست_نتيجة_أضف_فيلور` | `HtmlTestRunner.result.HtmlTestResult.addFailure` | دالة |
| `هتمل_تيست_رونير_نتيجة_هتمل_تيست_نتيجة_إيقاف_تيست` | `HtmlTestRunner.result.HtmlTestResult.stopTest` | دالة |
| `هتمل_تيست_رونير_نتيجة_هتمل_تيست_نتيجة_بدء_تيست` | `HtmlTestRunner.result.HtmlTestResult.startTest` | دالة |
| `هتمل_تيست_رونير_نتيجة_هتمل_تيست_نتيجة_برينت_خطأ_قائمة` | `HtmlTestRunner.result.HtmlTestResult.printErrorList` | دالة |
| `هتمل_تيست_رونير_نتيجة_هتمل_تيست_نتيجة_جلب_ديسكريبتيون` | `HtmlTestRunner.result.HtmlTestResult.getDescription` | دالة |
| `هتمل_تيست_رونير_نتيجة_هتمل_تيست_نتيجة_جلب_ريسولتس_سوماري` | `HtmlTestRunner.result.HtmlTestResult.get_results_summary` | دالة |
| `هتمل_تيست_رونير_نتيجة_هتمل_تيست_نتيجة_جينيرات_ريبورتس` | `HtmlTestRunner.result.HtmlTestResult.generate_reports` | دالة |
| `هتمل_تيست_رونير_نتيجة_هتمل_تيست_نتيجة_جينيرات_ملف` | `HtmlTestRunner.result.HtmlTestResult.generate_file` | دالة |
| `هتمل_تيست_رونير_رونير_UTF8` | `HtmlTestRunner.runner.UTF8` | ثابت |
| `هتمل_تيست_رونير_نتيجة_افتراضي_تيمبلات` | `HtmlTestRunner.result.DEFAULT_TEMPLATE` | ثابت |
