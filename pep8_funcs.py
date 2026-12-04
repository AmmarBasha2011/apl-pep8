"""مولّد تلقائياً — مكتبة pep8 لـ APL.

مكتبة pep8 للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pep8، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PEP8_FUNCS = {
    "بيب_8_أساس_ريبورت": "pep8.BaseReport",
    "بيب_8_أساس_ريبورت_إيقاف": "pep8.BaseReport.stop",
    "بيب_8_أساس_ريبورت_بدء": "pep8.BaseReport.start",
    "بيب_8_أساس_ريبورت_برينت_إحصاءات": "pep8.BaseReport.print_statistics",
    "بيب_8_أساس_ريبورت_برينت_بينتشمارك": "pep8.BaseReport.print_benchmark",
    "بيب_8_أساس_ريبورت_جلب_إحصاءات": "pep8.BaseReport.get_statistics",
    "بيب_8_أساس_ريبورت_جلب_عدد": "pep8.BaseReport.get_count",
    "بيب_8_أساس_ريبورت_جلب_ملف_ريسولتس": "pep8.BaseReport.get_file_results",
    "بيب_8_أساس_ريبورت_خطأ": "pep8.BaseReport.error",
    "بيب_8_أساس_ريبورت_ينكريمينت_لوجيكال_سطر": "pep8.BaseReport.increment_logical_line",
    "بيب_8_أساس_ريبورت_ينيت_ملف": "pep8.BaseReport.init_file",
    "بيب_8_اقرأ_إعداد": "pep8.read_config",
    "بيب_8_بارس_وديف": "pep8.parse_udiff",
    "بيب_8_بروسيس_خيارات": "pep8.process_options",
    "بيب_8_بريك_اراوند_بيناري_وبيراتور": "pep8.break_around_binary_operator",
    "بيب_8_بلانك_أسطر": "pep8.blank_lines",
    "بيب_8_بيثون_3000_باكتيكس": "pep8.python_3000_backticks",
    "بيب_8_بيثون_3000_ريس_فاصلة": "pep8.python_3000_raise_comma",
    "بيب_8_بيثون_3000_نوت_يكوال": "pep8.python_3000_not_equal",
    "بيب_8_بيثون_3000_يملك_مفتاح": "pep8.python_3000_has_key",
    "بيب_8_تابس_وبسوليت": "pep8.tabs_obsolete",
    "بيب_8_تابس_ور_سباسيس": "pep8.tabs_or_spaces",
    "بيب_8_تريلينج_بلانك_أسطر": "pep8.trailing_blank_lines",
    "بيب_8_تريلينج_وهيتيسباك": "pep8.trailing_whitespace",
    "بيب_8_تشيكير": "pep8.Checker",
    "بيب_8_تشيكير_بويلد_توكينس_سطر": "pep8.Checker.build_tokens_line",
    "بيب_8_تشيكير_تشيك_است": "pep8.Checker.check_ast",
    "بيب_8_تشيكير_تشيك_فيسيكال": "pep8.Checker.check_physical",
    "بيب_8_تشيكير_تشيك_كل": "pep8.Checker.check_all",
    "بيب_8_تشيكير_تشيك_لوجيكال": "pep8.Checker.check_logical",
    "بيب_8_تشيكير_جينيرات_توكينس": "pep8.Checker.generate_tokens",
    "بيب_8_تشيكير_ريبورت_ينفاليد_سينتاكس": "pep8.Checker.report_invalid_syntax",
    "بيب_8_تشيكير_ريدلين": "pep8.Checker.readline",
    "بيب_8_تشيكير_شغّل_تشيك": "pep8.Checker.run_check",
    "بيب_8_تشيكير_ميب_تشيك_فيسيكال": "pep8.Checker.maybe_check_physical",
    "بيب_8_تشيكير_ينيت_تشيكير_حالة": "pep8.Checker.init_checker_state",
    "بيب_8_جلب_بارسير": "pep8.get_parser",
    "بيب_8_ديف_ريبورت": "pep8.DiffReport",
    "بيب_8_ديف_ريبورت_خطأ": "pep8.DiffReport.error",
    "بيب_8_ريجيستير_تشيك": "pep8.register_check",
    "بيب_8_ريدلينيس": "pep8.readlines",
    "بيب_8_ستاندارد_ريبورت": "pep8.StandardReport",
    "بيب_8_ستاندارد_ريبورت_جلب_ملف_ريسولتس": "pep8.StandardReport.get_file_results",
    "بيب_8_ستاندارد_ريبورت_خطأ": "pep8.StandardReport.error",
    "بيب_8_ستاندارد_ريبورت_ينيت_ملف": "pep8.StandardReport.init_file",
    "بيب_8_ستدين_جلب_قيمة": "pep8.stdin_get_value",
    "بيب_8_ستيل_جويد": "pep8.StyleGuide",
    "بيب_8_ستيل_جويد_تشيك_فيليس": "pep8.StyleGuide.check_files",
    "بيب_8_ستيل_جويد_جلب_تشيكس": "pep8.StyleGuide.get_checks",
    "بيب_8_ستيل_جويد_يجنور_كود": "pep8.StyleGuide.ignore_code",
    "بيب_8_ستيل_جويد_يكسكلوديد": "pep8.StyleGuide.excluded",
    "بيب_8_ستيل_جويد_ينبوت_دير": "pep8.StyleGuide.input_dir",
    "بيب_8_ستيل_جويد_ينبوت_ملف": "pep8.StyleGuide.input_file",
    "بيب_8_ستيل_جويد_ينيت_ريبورت": "pep8.StyleGuide.init_report",
    "بيب_8_فيلينام_طابق": "pep8.filename_match",
    "بيب_8_كومباريسون_إلى_سينجليتون": "pep8.comparison_to_singleton",
    "بيب_8_كومباريسون_نوع": "pep8.comparison_type",
    "بيب_8_كومباريسون_نيجاتيف": "pep8.comparison_negative",
    "بيب_8_كومباوند_ستاتيمينتس": "pep8.compound_statements",
    "بيب_8_كونتينويد_يندينتاتيون": "pep8.continued_indentation",
    "بيب_8_ماكسيموم_سطر_طول": "pep8.maximum_line_length",
    "بيب_8_ملف_ريبورت": "pep8.FileReport",
    "بيب_8_موت_نص": "pep8.mute_string",
    "بيب_8_مودول_يمبورتس_عند_توب_من_ملف": "pep8.module_imports_on_top_of_file",
    "بيب_8_ميسينج_وهيتيسباك": "pep8.missing_whitespace",
    "بيب_8_ميسينج_وهيتيسباك_اراوند_وبيراتور": "pep8.missing_whitespace_around_operator",
    "بيب_8_نورماليز_باثس": "pep8.normalize_paths",
    "بيب_8_وهيتيسباك_اراوند_فاصلة": "pep8.whitespace_around_comma",
    "بيب_8_وهيتيسباك_اراوند_كيوردس": "pep8.whitespace_around_keywords",
    "بيب_8_وهيتيسباك_اراوند_ناميد_باراميتير_يكوالس": "pep8.whitespace_around_named_parameter_equals",
    "بيب_8_وهيتيسباك_اراوند_وبيراتور": "pep8.whitespace_around_operator",
    "بيب_8_وهيتيسباك_قبل_باراميتيرس": "pep8.whitespace_before_parameters",
    "بيب_8_وهيتيسباك_قبل_كومينت": "pep8.whitespace_before_comment",
    "بيب_8_يكسباند_يندينت": "pep8.expand_indent",
    "بيب_8_يكسبليسيت_سطر_اربط": "pep8.explicit_line_join",
    "بيب_8_يكسترانياوس_وهيتيسباك": "pep8.extraneous_whitespace",
    "بيب_8_يمبورتس_عند_سيبارات_أسطر": "pep8.imports_on_separate_lines",
    "بيب_8_يندينتاتيون": "pep8.indentation",
    "بيب_8_ينيت_تشيكس_ريجيستري": "pep8.init_checks_registry",
}

PEP8_CONSTS = {
    "بيب_8_MAX_LINE_طول": "pep8.MAX_LINE_LENGTH",
    "بيب_8_USER_إعداد": "pep8.USER_CONFIG",
    "بيب_8_افتراضي_استثناء": "pep8.DEFAULT_EXCLUDE",
    "بيب_8_افتراضي_يجنور": "pep8.DEFAULT_IGNORE",
    "بيب_8_تيستسويت_PATH": "pep8.TESTSUITE_PATH",
    "بيب_8_كومينت_WITH_NL": "pep8.COMMENT_WITH_NL",
}

IMPORT_MODULES = ['pep8']
IMPORT_CHECK = r"(?<![\w.])(?:pep8)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PEP8_HELP = [
    "# pep8 - مكتبة pep8 للغة APL",
]

_PEP8_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pep8_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PEP8_CONSTS:
        return PEP8_CONSTS[word]
    if word in PEP8_FUNCS:
        return PEP8_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PEP8_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PEP8_TOKEN.sub(_pep8_replace, text)
