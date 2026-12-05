# مكتبة bumpver للغة APL

مكتبة bumpver للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `bumpver`.

## التثبيت

```
عمار مكتبة تحميل bumpver
```

أو من داخل مشروعك:

```apl
استورد bumpver
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `bumpver`، فلازم تكون متسطبة:

```
pip install bumpver
```

## الكلمات اللي بتضيفها

**115 عنصراً عربياً** (الدوال: 90، الثوابت: 25).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بومبفير_إعداد_إعداد` | `bumpver.config.Config` | دالة |
| `بومبفير_إعداد_افتراضي_إعداد` | `bumpver.config.default_config` | دالة |
| `بومبفير_إعداد_اكتب_كونتينت` | `bumpver.config.write_content` | دالة |
| `بومبفير_إعداد_بارس` | `bumpver.config.parse` | دالة |
| `بومبفير_إعداد_بروجيكت_كونتيكست` | `bumpver.config.ProjectContext` | دالة |
| `بومبفير_إعداد_تاج_سكوب` | `bumpver.config.TagScope` | دالة |
| `بومبفير_إعداد_ينيت` | `bumpver.config.init` | دالة |
| `بومبفير_إعداد_ينيت_بروجيكت_كتكس` | `bumpver.config.init_project_ctx` | دالة |
| `بومبفير_باتيرنس_باتيرن` | `bumpver.patterns.Pattern` | دالة |
| `بومبفير_بارس_باتيرن_طابق` | `bumpver.parse.PatternMatch` | دالة |
| `بومبفير_بارس_تكرار_مطابقات` | `bumpver.parse.iter_matches` | دالة |
| `بومبفير_بارس_سطر_سبان` | `bumpver.parse.LineSpan` | دالة |
| `بومبفير_بيسيكس_كوت` | `bumpver.pysix.quote` | دالة |
| `بومبفير_ريجيكسفمت_بيكسبر_ريجيكس` | `bumpver.regexfmt.pyexpr_regex` | دالة |
| `بومبفير_ريجيكسفمت_ريجيكس_101_ورل` | `bumpver.regexfmt.regex101_url` | دالة |
| `بومبفير_ريجيكسفمت_فورمات_ريجيكس` | `bumpver.regexfmt.format_regex` | دالة |
| `بومبفير_ريوريت_تكرار_مسار_باتيرنس_عناصر` | `bumpver.rewrite.iter_path_patterns_items` | دالة |
| `بومبفير_ريوريت_ديتيكت_سطر_سيب` | `bumpver.rewrite.detect_line_sep` | دالة |
| `بومبفير_ريوريت_ديف_أسطر` | `bumpver.rewrite.diff_lines` | دالة |
| `بومبفير_ريوريت_ريوريتين_ملف_بيانات` | `bumpver.rewrite.RewrittenFileData` | دالة |
| `بومبفير_ريوريت_نو_باتيرن_طابق` | `bumpver.rewrite.NoPatternMatch` | دالة |
| `بومبفير_سيتوبتولس_ف_65_فيرسيون_بارس` | `bumpver.setuptools_v65_version.parse` | دالة |
| `بومبفير_سيتوبتولس_ف_65_فيرسيون_فيرسيون` | `bumpver.setuptools_v65_version.Version` | دالة |
| `بومبفير_سيتوبتولس_ف_65_فيرسيون_ليجاسي_فيرسيون` | `bumpver.setuptools_v65_version.LegacyVersion` | دالة |
| `بومبفير_سيتوبتولس_ف_65_فيرسيون_نيجاتيف_ينفينيتي_نوع` | `bumpver.setuptools_v65_version.NegativeInfinityType` | دالة |
| `بومبفير_سيتوبتولس_ف_65_فيرسيون_ينفاليد_فيرسيون` | `bumpver.setuptools_v65_version.InvalidVersion` | دالة |
| `بومبفير_سيتوبتولس_ف_65_فيرسيون_ينفينيتي_نوع` | `bumpver.setuptools_v65_version.InfinityType` | دالة |
| `بومبفير_ف_1_باتيرنس_كومبيل_باتيرن` | `bumpver.v1patterns.compile_pattern` | دالة |
| `بومبفير_ف_1_باتيرنس_كومبيل_باتيرنس` | `bumpver.v1patterns.compile_patterns` | دالة |
| `بومبفير_ف_1_ريوريت_تكرار_ريوريتين` | `bumpver.v1rewrite.iter_rewritten` | دالة |
| `بومبفير_ف_1_ريوريت_ديف` | `bumpver.v1rewrite.diff` | دالة |
| `بومبفير_ف_1_ريوريت_رفد_فروم_كونتينت` | `bumpver.v1rewrite.rfd_from_content` | دالة |
| `بومبفير_ف_1_ريوريت_ريوريت_أسطر` | `bumpver.v1rewrite.rewrite_lines` | دالة |
| `بومبفير_ف_1_ريوريت_ريوريت_فيليس` | `bumpver.v1rewrite.rewrite_files` | دالة |
| `بومبفير_ف_1_فيرسيون_بارس_فيرسيون_معلومات` | `bumpver.v1version.parse_version_info` | دالة |
| `بومبفير_ف_1_فيرسيون_فورمات_فيرسيون` | `bumpver.v1version.format_version` | دالة |
| `بومبفير_ف_1_فيرسيون_كال_معلومات` | `bumpver.v1version.cal_info` | دالة |
| `بومبفير_ف_1_فيرسيون_هل_فاليد` | `bumpver.v1version.is_valid` | دالة |
| `بومبفير_ف_1_فيرسيون_ينكر` | `bumpver.v1version.incr` | دالة |
| `بومبفير_ف_2_باتيرنس_كومبيل_باتيرن` | `bumpver.v2patterns.compile_pattern` | دالة |
| `بومبفير_ف_2_باتيرنس_كومبيل_باتيرنس` | `bumpver.v2patterns.compile_patterns` | دالة |
| `بومبفير_ف_2_باتيرنس_نورماليز_باتيرن` | `bumpver.v2patterns.normalize_pattern` | دالة |
| `بومبفير_ف_2_ريوريت_تكرار_ريوريتين` | `bumpver.v2rewrite.iter_rewritten` | دالة |
| `بومبفير_ف_2_ريوريت_ديف` | `bumpver.v2rewrite.diff` | دالة |
| `بومبفير_ف_2_ريوريت_رفد_فروم_كونتينت` | `bumpver.v2rewrite.rfd_from_content` | دالة |
| `بومبفير_ف_2_ريوريت_ريوريت_أسطر` | `bumpver.v2rewrite.rewrite_lines` | دالة |
| `بومبفير_ف_2_ريوريت_ريوريت_فيليس` | `bumpver.v2rewrite.rewrite_files` | دالة |
| `بومبفير_ف_2_فيرسيون_بارس_فيرسيون_معلومات` | `bumpver.v2version.parse_version_info` | دالة |
| `بومبفير_ف_2_فيرسيون_بارس_فيلد_قيم_إلى_سينفو` | `bumpver.v2version.parse_field_values_to_cinfo` | دالة |
| `بومبفير_ف_2_فيرسيون_بارس_فيلد_قيم_إلى_فينفو` | `bumpver.v2version.parse_field_values_to_vinfo` | دالة |
| `بومبفير_ف_2_فيرسيون_فورمات_فيرسيون` | `bumpver.v2version.format_version` | دالة |
| `بومبفير_ف_2_فيرسيون_فورماتيد_سيج` | `bumpver.v2version.FormatedSeg` | دالة |
| `بومبفير_ف_2_فيرسيون_كال_معلومات` | `bumpver.v2version.cal_info` | دالة |
| `بومبفير_ف_2_فيرسيون_هل_فاليد` | `bumpver.v2version.is_valid` | دالة |
| `بومبفير_ف_2_فيرسيون_هل_فاليد_أسبوع_باتيرن` | `bumpver.v2version.is_valid_week_pattern` | دالة |
| `بومبفير_ف_2_فيرسيون_ينكر` | `bumpver.v2version.incr` | دالة |
| `بومبفير_فكس_اسيرت_الويد_برانتش` | `bumpver.vcs.assert_allowed_branch` | دالة |
| `بومبفير_فكس_اسيرت_نوت_ديرتي` | `bumpver.vcs.assert_not_dirty` | دالة |
| `بومبفير_فكس_جلب_تاجس` | `bumpver.vcs.get_tags` | دالة |
| `بومبفير_فكس_جلب_فكس_ابي` | `bumpver.vcs.get_vcs_api` | دالة |
| `بومبفير_فكس_فكسابي` | `bumpver.vcs.VCSAPI` | دالة |
| `بومبفير_فكس_فكسابي_أضف` | `bumpver.vcs.VCSAPI.add` | دالة |
| `بومبفير_فكس_فكسابي_بوش` | `bumpver.vcs.VCSAPI.push` | دالة |
| `بومبفير_فكس_فكسابي_بوش_تاج` | `bumpver.vcs.VCSAPI.push_tag` | دالة |
| `بومبفير_فكس_فكسابي_تاج` | `bumpver.vcs.VCSAPI.tag` | دالة |
| `بومبفير_فكس_فكسابي_جلب_ريموت` | `bumpver.vcs.VCSAPI.get_remote` | دالة |
| `بومبفير_فكس_فكسابي_ستاتوس` | `bumpver.vcs.VCSAPI.status` | دالة |
| `بومبفير_فكس_فكسابي_فيتش` | `bumpver.vcs.VCSAPI.fetch` | دالة |
| `بومبفير_فكس_فكسابي_كورينت_برانتش` | `bumpver.vcs.VCSAPI.current_branch` | دالة |
| `بومبفير_فكس_فكسابي_كوميت` | `bumpver.vcs.VCSAPI.commit` | دالة |
| `بومبفير_فكس_فكسابي_لس_تاجس` | `bumpver.vcs.VCSAPI.ls_tags` | دالة |
| `بومبفير_فكس_فكسابي_لس_تاجس_برانتش` | `bumpver.vcs.VCSAPI.ls_tags_branch` | دالة |
| `بومبفير_فكس_كوميت` | `bumpver.vcs.commit` | دالة |
| `بومبفير_فيرسيون_V_1_فيرسيون_معلومات` | `bumpver.version.V1VersionInfo` | دالة |
| `بومبفير_فيرسيون_V_1_كاليندار_معلومات` | `bumpver.version.V1CalendarInfo` | دالة |
| `بومبفير_فيرسيون_V_2_فيرسيون_معلومات` | `bumpver.version.V2VersionInfo` | دالة |
| `بومبفير_فيرسيون_V_2_كاليندار_معلومات` | `bumpver.version.V2CalendarInfo` | دالة |
| `بومبفير_فيرسيون_إلى_بيب_440` | `bumpver.version.to_pep440` | دالة |
| `بومبفير_فيرسيون_باتيرن_خطأ` | `bumpver.version.PatternError` | دالة |
| `بومبفير_فيرسيون_بارس_فيرسيون` | `bumpver.version.parse_version` | دالة |
| `بومبفير_فيرسيون_تاريخ_فروم_دوي` | `bumpver.version.date_from_doy` | دالة |
| `بومبفير_فيرسيون_كوارتير_فروم_شهر` | `bumpver.version.quarter_from_month` | دالة |
| `بومبفير_فيرسيون_هل_زيرو_فال` | `bumpver.version.is_zero_val` | دالة |
| `بومبفير_كلي_جلب_ديف` | `bumpver.cli.get_diff` | دالة |
| `بومبفير_كلي_جلب_لاتيست_فكس_فيرسيون_تاج` | `bumpver.cli.get_latest_vcs_version_tag` | دالة |
| `بومبفير_كلي_فيرسيون_خيارات` | `bumpver.cli.version_options` | دالة |
| `بومبفير_كلي_ينكر_ديسباتش` | `bumpver.cli.incr_dispatch` | دالة |
| `بومبفير_هوكس_شغّل` | `bumpver.hooks.run` | دالة |
| `بومبفير_وتيلس_ميمو` | `bumpver.utils.memo` | دالة |
| `بومبفير_وتيلس_نو` | `bumpver.utils.now` | دالة |
| `بومبفير_إعداد_افتراضي_TAG_SCOPE` | `bumpver.config.DEFAULT_TAG_SCOPE` | ثابت |
| `بومبفير_إعداد_افتراضي_TAG_ميساج` | `bumpver.config.DEFAULT_TAG_MESSAGE` | ثابت |
| `بومبفير_إعداد_افتراضي_TOML_DOT_بومبفير_STR` | `bumpver.config.DEFAULT_TOML_DOT_BUMPVER_STR` | ثابت |
| `بومبفير_إعداد_افتراضي_TOML_SETUP_PY_STR` | `bumpver.config.DEFAULT_TOML_SETUP_PY_STR` | ثابت |
| `بومبفير_إعداد_افتراضي_TOML_بومبفير_STR` | `bumpver.config.DEFAULT_TOML_BUMPVER_STR` | ثابت |
| `بومبفير_إعداد_افتراضي_TOML_بيبروجيكت_STR` | `bumpver.config.DEFAULT_TOML_PYPROJECT_STR` | ثابت |
| `بومبفير_إعداد_افتراضي_TOML_بيكالفير_STR` | `bumpver.config.DEFAULT_TOML_PYCALVER_STR` | ثابت |
| `بومبفير_إعداد_افتراضي_TOML_ريدم_MD_STR` | `bumpver.config.DEFAULT_TOML_README_MD_STR` | ثابت |
| `بومبفير_إعداد_افتراضي_TOML_ريدم_RST_STR` | `bumpver.config.DEFAULT_TOML_README_RST_STR` | ثابت |
| `بومبفير_إعداد_افتراضي_بومبفير_TOML_BASE_TMPL` | `bumpver.config.DEFAULT_BUMPVER_TOML_BASE_TMPL` | ثابت |
| `بومبفير_إعداد_افتراضي_بيبروجيكت_TOML_BASE_TMPL` | `bumpver.config.DEFAULT_PYPROJECT_TOML_BASE_TMPL` | ثابت |
| `بومبفير_إعداد_افتراضي_كوميت_ميساج` | `bumpver.config.DEFAULT_COMMIT_MESSAGE` | ثابت |
| `بومبفير_إعداد_افتراضي_كونفيجبارسير_BASE_TMPL` | `bumpver.config.DEFAULT_CONFIGPARSER_BASE_TMPL` | ثابت |
| `بومبفير_إعداد_افتراضي_كونفيجبارسير_SETUP_CFG_STR` | `bumpver.config.DEFAULT_CONFIGPARSER_SETUP_CFG_STR` | ثابت |
| `بومبفير_إعداد_افتراضي_كونفيجبارسير_SETUP_PY_STR` | `bumpver.config.DEFAULT_CONFIGPARSER_SETUP_PY_STR` | ثابت |
| `بومبفير_إعداد_افتراضي_كونفيجبارسير_ريدم_MD_STR` | `bumpver.config.DEFAULT_CONFIGPARSER_README_MD_STR` | ثابت |
| `بومبفير_إعداد_افتراضي_كونفيجبارسير_ريدم_RST_STR` | `bumpver.config.DEFAULT_CONFIGPARSER_README_RST_STR` | ثابت |
| `بومبفير_إعداد_تاج_سكوب_افتراضي` | `bumpver.config.TagScope.DEFAULT` | ثابت |
| `بومبفير_إعداد_تاج_سكوب_برانتش` | `bumpver.config.TagScope.BRANCH` | ثابت |
| `بومبفير_إعداد_تاج_سكوب_جلوبال` | `bumpver.config.TagScope.GLOBAL` | ثابت |
| `بومبفير_بيسيكس_PY2` | `bumpver.pysix.PY2` | ثابت |
| `بومبفير_ريجيكسفمت_URL_تيمبلات` | `bumpver.regexfmt.URL_TEMPLATE` | ثابت |
| `بومبفير_سيتوبتولس_ف_65_فيرسيون_فيرسيون_باتيرن` | `bumpver.setuptools_v65_version.VERSION_PATTERN` | ثابت |
| `بومبفير_ف_1_باتيرنس_بيكالفير_باتيرن` | `bumpver.v1patterns.PYCALVER_PATTERN` | ثابت |
| `بومبفير_فكس_برانتش_باتيرن` | `bumpver.vcs.BRANCH_PATTERN` | ثابت |
