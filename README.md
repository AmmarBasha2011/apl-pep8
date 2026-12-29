Last updated: 2026-12-04

# مكتبة pep8 للغة APL

مكتبة pep8 للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `pep8`.

## التثبيت

```
عمار مكتبة تحميل pep8
```

أو من داخل مشروعك:

```apl
استورد pep8
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `pep8`، فلازم تكون متسطبة:

```
pip install pep8
```

## الكلمات اللي بتضيفها

**85 عنصراً عربياً** (الدوال: 79، الثوابت: 6).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بيب_8_أساس_ريبورت` | `pep8.BaseReport` | دالة |
| `بيب_8_أساس_ريبورت_إيقاف` | `pep8.BaseReport.stop` | دالة |
| `بيب_8_أساس_ريبورت_بدء` | `pep8.BaseReport.start` | دالة |
| `بيب_8_أساس_ريبورت_برينت_إحصاءات` | `pep8.BaseReport.print_statistics` | دالة |
| `بيب_8_أساس_ريبورت_برينت_بينتشمارك` | `pep8.BaseReport.print_benchmark` | دالة |
| `بيب_8_أساس_ريبورت_جلب_إحصاءات` | `pep8.BaseReport.get_statistics` | دالة |
| `بيب_8_أساس_ريبورت_جلب_عدد` | `pep8.BaseReport.get_count` | دالة |
| `بيب_8_أساس_ريبورت_جلب_ملف_ريسولتس` | `pep8.BaseReport.get_file_results` | دالة |
| `بيب_8_أساس_ريبورت_خطأ` | `pep8.BaseReport.error` | دالة |
| `بيب_8_أساس_ريبورت_ينكريمينت_لوجيكال_سطر` | `pep8.BaseReport.increment_logical_line` | دالة |
| `بيب_8_أساس_ريبورت_ينيت_ملف` | `pep8.BaseReport.init_file` | دالة |
| `بيب_8_اقرأ_إعداد` | `pep8.read_config` | دالة |
| `بيب_8_بارس_وديف` | `pep8.parse_udiff` | دالة |
| `بيب_8_بروسيس_خيارات` | `pep8.process_options` | دالة |
| `بيب_8_بريك_اراوند_بيناري_وبيراتور` | `pep8.break_around_binary_operator` | دالة |
| `بيب_8_بلانك_أسطر` | `pep8.blank_lines` | دالة |
| `بيب_8_بيثون_3000_باكتيكس` | `pep8.python_3000_backticks` | دالة |
| `بيب_8_بيثون_3000_ريس_فاصلة` | `pep8.python_3000_raise_comma` | دالة |
| `بيب_8_بيثون_3000_نوت_يكوال` | `pep8.python_3000_not_equal` | دالة |
| `بيب_8_بيثون_3000_يملك_مفتاح` | `pep8.python_3000_has_key` | دالة |
| `بيب_8_تابس_وبسوليت` | `pep8.tabs_obsolete` | دالة |
| `بيب_8_تابس_ور_سباسيس` | `pep8.tabs_or_spaces` | دالة |
| `بيب_8_تريلينج_بلانك_أسطر` | `pep8.trailing_blank_lines` | دالة |
| `بيب_8_تريلينج_وهيتيسباك` | `pep8.trailing_whitespace` | دالة |
| `بيب_8_تشيكير` | `pep8.Checker` | دالة |
| `بيب_8_تشيكير_بويلد_توكينس_سطر` | `pep8.Checker.build_tokens_line` | دالة |
| `بيب_8_تشيكير_تشيك_است` | `pep8.Checker.check_ast` | دالة |
| `بيب_8_تشيكير_تشيك_فيسيكال` | `pep8.Checker.check_physical` | دالة |
| `بيب_8_تشيكير_تشيك_كل` | `pep8.Checker.check_all` | دالة |
| `بيب_8_تشيكير_تشيك_لوجيكال` | `pep8.Checker.check_logical` | دالة |
| `بيب_8_تشيكير_جينيرات_توكينس` | `pep8.Checker.generate_tokens` | دالة |
| `بيب_8_تشيكير_ريبورت_ينفاليد_سينتاكس` | `pep8.Checker.report_invalid_syntax` | دالة |
| `بيب_8_تشيكير_ريدلين` | `pep8.Checker.readline` | دالة |
| `بيب_8_تشيكير_شغّل_تشيك` | `pep8.Checker.run_check` | دالة |
| `بيب_8_تشيكير_ميب_تشيك_فيسيكال` | `pep8.Checker.maybe_check_physical` | دالة |
| `بيب_8_تشيكير_ينيت_تشيكير_حالة` | `pep8.Checker.init_checker_state` | دالة |
| `بيب_8_جلب_بارسير` | `pep8.get_parser` | دالة |
| `بيب_8_ديف_ريبورت` | `pep8.DiffReport` | دالة |
| `بيب_8_ديف_ريبورت_خطأ` | `pep8.DiffReport.error` | دالة |
| `بيب_8_ريجيستير_تشيك` | `pep8.register_check` | دالة |
| `بيب_8_ريدلينيس` | `pep8.readlines` | دالة |
| `بيب_8_ستاندارد_ريبورت` | `pep8.StandardReport` | دالة |
| `بيب_8_ستاندارد_ريبورت_جلب_ملف_ريسولتس` | `pep8.StandardReport.get_file_results` | دالة |
| `بيب_8_ستاندارد_ريبورت_خطأ` | `pep8.StandardReport.error` | دالة |
| `بيب_8_ستاندارد_ريبورت_ينيت_ملف` | `pep8.StandardReport.init_file` | دالة |
| `بيب_8_ستدين_جلب_قيمة` | `pep8.stdin_get_value` | دالة |
| `بيب_8_ستيل_جويد` | `pep8.StyleGuide` | دالة |
| `بيب_8_ستيل_جويد_تشيك_فيليس` | `pep8.StyleGuide.check_files` | دالة |
| `بيب_8_ستيل_جويد_جلب_تشيكس` | `pep8.StyleGuide.get_checks` | دالة |
| `بيب_8_ستيل_جويد_يجنور_كود` | `pep8.StyleGuide.ignore_code` | دالة |
| `بيب_8_ستيل_جويد_يكسكلوديد` | `pep8.StyleGuide.excluded` | دالة |
| `بيب_8_ستيل_جويد_ينبوت_دير` | `pep8.StyleGuide.input_dir` | دالة |
| `بيب_8_ستيل_جويد_ينبوت_ملف` | `pep8.StyleGuide.input_file` | دالة |
| `بيب_8_ستيل_جويد_ينيت_ريبورت` | `pep8.StyleGuide.init_report` | دالة |
| `بيب_8_فيلينام_طابق` | `pep8.filename_match` | دالة |
| `بيب_8_كومباريسون_إلى_سينجليتون` | `pep8.comparison_to_singleton` | دالة |
| `بيب_8_كومباريسون_نوع` | `pep8.comparison_type` | دالة |
| `بيب_8_كومباريسون_نيجاتيف` | `pep8.comparison_negative` | دالة |
| `بيب_8_كومباوند_ستاتيمينتس` | `pep8.compound_statements` | دالة |
| `بيب_8_كونتينويد_يندينتاتيون` | `pep8.continued_indentation` | دالة |
| `بيب_8_ماكسيموم_سطر_طول` | `pep8.maximum_line_length` | دالة |
| `بيب_8_ملف_ريبورت` | `pep8.FileReport` | دالة |
| `بيب_8_موت_نص` | `pep8.mute_string` | دالة |
| `بيب_8_مودول_يمبورتس_عند_توب_من_ملف` | `pep8.module_imports_on_top_of_file` | دالة |
| `بيب_8_ميسينج_وهيتيسباك` | `pep8.missing_whitespace` | دالة |
| `بيب_8_ميسينج_وهيتيسباك_اراوند_وبيراتور` | `pep8.missing_whitespace_around_operator` | دالة |
| `بيب_8_نورماليز_باثس` | `pep8.normalize_paths` | دالة |
| `بيب_8_وهيتيسباك_اراوند_فاصلة` | `pep8.whitespace_around_comma` | دالة |
| `بيب_8_وهيتيسباك_اراوند_كيوردس` | `pep8.whitespace_around_keywords` | دالة |
| `بيب_8_وهيتيسباك_اراوند_ناميد_باراميتير_يكوالس` | `pep8.whitespace_around_named_parameter_equals` | دالة |
| `بيب_8_وهيتيسباك_اراوند_وبيراتور` | `pep8.whitespace_around_operator` | دالة |
| `بيب_8_وهيتيسباك_قبل_باراميتيرس` | `pep8.whitespace_before_parameters` | دالة |
| `بيب_8_وهيتيسباك_قبل_كومينت` | `pep8.whitespace_before_comment` | دالة |
| `بيب_8_يكسباند_يندينت` | `pep8.expand_indent` | دالة |
| `بيب_8_يكسبليسيت_سطر_اربط` | `pep8.explicit_line_join` | دالة |
| `بيب_8_يكسترانياوس_وهيتيسباك` | `pep8.extraneous_whitespace` | دالة |
| `بيب_8_يمبورتس_عند_سيبارات_أسطر` | `pep8.imports_on_separate_lines` | دالة |
| `بيب_8_يندينتاتيون` | `pep8.indentation` | دالة |
| `بيب_8_ينيت_تشيكس_ريجيستري` | `pep8.init_checks_registry` | دالة |
| `بيب_8_MAX_LINE_طول` | `pep8.MAX_LINE_LENGTH` | ثابت |
| `بيب_8_USER_إعداد` | `pep8.USER_CONFIG` | ثابت |
| `بيب_8_افتراضي_استثناء` | `pep8.DEFAULT_EXCLUDE` | ثابت |
| `بيب_8_افتراضي_يجنور` | `pep8.DEFAULT_IGNORE` | ثابت |
| `بيب_8_تيستسويت_PATH` | `pep8.TESTSUITE_PATH` | ثابت |
| `بيب_8_كومينت_WITH_NL` | `pep8.COMMENT_WITH_NL` | ثابت |
