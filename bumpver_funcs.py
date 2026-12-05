"""مولّد تلقائياً — مكتبة bumpver لـ APL.

مكتبة bumpver للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية bumpver، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

BUMPVER_FUNCS = {
    "بومبفير_إعداد_إعداد": "bumpver.config.Config",
    "بومبفير_إعداد_افتراضي_إعداد": "bumpver.config.default_config",
    "بومبفير_إعداد_اكتب_كونتينت": "bumpver.config.write_content",
    "بومبفير_إعداد_بارس": "bumpver.config.parse",
    "بومبفير_إعداد_بروجيكت_كونتيكست": "bumpver.config.ProjectContext",
    "بومبفير_إعداد_تاج_سكوب": "bumpver.config.TagScope",
    "بومبفير_إعداد_ينيت": "bumpver.config.init",
    "بومبفير_إعداد_ينيت_بروجيكت_كتكس": "bumpver.config.init_project_ctx",
    "بومبفير_باتيرنس_باتيرن": "bumpver.patterns.Pattern",
    "بومبفير_بارس_باتيرن_طابق": "bumpver.parse.PatternMatch",
    "بومبفير_بارس_تكرار_مطابقات": "bumpver.parse.iter_matches",
    "بومبفير_بارس_سطر_سبان": "bumpver.parse.LineSpan",
    "بومبفير_بيسيكس_كوت": "bumpver.pysix.quote",
    "بومبفير_ريجيكسفمت_بيكسبر_ريجيكس": "bumpver.regexfmt.pyexpr_regex",
    "بومبفير_ريجيكسفمت_ريجيكس_101_ورل": "bumpver.regexfmt.regex101_url",
    "بومبفير_ريجيكسفمت_فورمات_ريجيكس": "bumpver.regexfmt.format_regex",
    "بومبفير_ريوريت_تكرار_مسار_باتيرنس_عناصر": "bumpver.rewrite.iter_path_patterns_items",
    "بومبفير_ريوريت_ديتيكت_سطر_سيب": "bumpver.rewrite.detect_line_sep",
    "بومبفير_ريوريت_ديف_أسطر": "bumpver.rewrite.diff_lines",
    "بومبفير_ريوريت_ريوريتين_ملف_بيانات": "bumpver.rewrite.RewrittenFileData",
    "بومبفير_ريوريت_نو_باتيرن_طابق": "bumpver.rewrite.NoPatternMatch",
    "بومبفير_سيتوبتولس_ف_65_فيرسيون_بارس": "bumpver.setuptools_v65_version.parse",
    "بومبفير_سيتوبتولس_ف_65_فيرسيون_فيرسيون": "bumpver.setuptools_v65_version.Version",
    "بومبفير_سيتوبتولس_ف_65_فيرسيون_ليجاسي_فيرسيون": "bumpver.setuptools_v65_version.LegacyVersion",
    "بومبفير_سيتوبتولس_ف_65_فيرسيون_نيجاتيف_ينفينيتي_نوع": "bumpver.setuptools_v65_version.NegativeInfinityType",
    "بومبفير_سيتوبتولس_ف_65_فيرسيون_ينفاليد_فيرسيون": "bumpver.setuptools_v65_version.InvalidVersion",
    "بومبفير_سيتوبتولس_ف_65_فيرسيون_ينفينيتي_نوع": "bumpver.setuptools_v65_version.InfinityType",
    "بومبفير_ف_1_باتيرنس_كومبيل_باتيرن": "bumpver.v1patterns.compile_pattern",
    "بومبفير_ف_1_باتيرنس_كومبيل_باتيرنس": "bumpver.v1patterns.compile_patterns",
    "بومبفير_ف_1_ريوريت_تكرار_ريوريتين": "bumpver.v1rewrite.iter_rewritten",
    "بومبفير_ف_1_ريوريت_ديف": "bumpver.v1rewrite.diff",
    "بومبفير_ف_1_ريوريت_رفد_فروم_كونتينت": "bumpver.v1rewrite.rfd_from_content",
    "بومبفير_ف_1_ريوريت_ريوريت_أسطر": "bumpver.v1rewrite.rewrite_lines",
    "بومبفير_ف_1_ريوريت_ريوريت_فيليس": "bumpver.v1rewrite.rewrite_files",
    "بومبفير_ف_1_فيرسيون_بارس_فيرسيون_معلومات": "bumpver.v1version.parse_version_info",
    "بومبفير_ف_1_فيرسيون_فورمات_فيرسيون": "bumpver.v1version.format_version",
    "بومبفير_ف_1_فيرسيون_كال_معلومات": "bumpver.v1version.cal_info",
    "بومبفير_ف_1_فيرسيون_هل_فاليد": "bumpver.v1version.is_valid",
    "بومبفير_ف_1_فيرسيون_ينكر": "bumpver.v1version.incr",
    "بومبفير_ف_2_باتيرنس_كومبيل_باتيرن": "bumpver.v2patterns.compile_pattern",
    "بومبفير_ف_2_باتيرنس_كومبيل_باتيرنس": "bumpver.v2patterns.compile_patterns",
    "بومبفير_ف_2_باتيرنس_نورماليز_باتيرن": "bumpver.v2patterns.normalize_pattern",
    "بومبفير_ف_2_ريوريت_تكرار_ريوريتين": "bumpver.v2rewrite.iter_rewritten",
    "بومبفير_ف_2_ريوريت_ديف": "bumpver.v2rewrite.diff",
    "بومبفير_ف_2_ريوريت_رفد_فروم_كونتينت": "bumpver.v2rewrite.rfd_from_content",
    "بومبفير_ف_2_ريوريت_ريوريت_أسطر": "bumpver.v2rewrite.rewrite_lines",
    "بومبفير_ف_2_ريوريت_ريوريت_فيليس": "bumpver.v2rewrite.rewrite_files",
    "بومبفير_ف_2_فيرسيون_بارس_فيرسيون_معلومات": "bumpver.v2version.parse_version_info",
    "بومبفير_ف_2_فيرسيون_بارس_فيلد_قيم_إلى_سينفو": "bumpver.v2version.parse_field_values_to_cinfo",
    "بومبفير_ف_2_فيرسيون_بارس_فيلد_قيم_إلى_فينفو": "bumpver.v2version.parse_field_values_to_vinfo",
    "بومبفير_ف_2_فيرسيون_فورمات_فيرسيون": "bumpver.v2version.format_version",
    "بومبفير_ف_2_فيرسيون_فورماتيد_سيج": "bumpver.v2version.FormatedSeg",
    "بومبفير_ف_2_فيرسيون_كال_معلومات": "bumpver.v2version.cal_info",
    "بومبفير_ف_2_فيرسيون_هل_فاليد": "bumpver.v2version.is_valid",
    "بومبفير_ف_2_فيرسيون_هل_فاليد_أسبوع_باتيرن": "bumpver.v2version.is_valid_week_pattern",
    "بومبفير_ف_2_فيرسيون_ينكر": "bumpver.v2version.incr",
    "بومبفير_فكس_اسيرت_الويد_برانتش": "bumpver.vcs.assert_allowed_branch",
    "بومبفير_فكس_اسيرت_نوت_ديرتي": "bumpver.vcs.assert_not_dirty",
    "بومبفير_فكس_جلب_تاجس": "bumpver.vcs.get_tags",
    "بومبفير_فكس_جلب_فكس_ابي": "bumpver.vcs.get_vcs_api",
    "بومبفير_فكس_فكسابي": "bumpver.vcs.VCSAPI",
    "بومبفير_فكس_فكسابي_أضف": "bumpver.vcs.VCSAPI.add",
    "بومبفير_فكس_فكسابي_بوش": "bumpver.vcs.VCSAPI.push",
    "بومبفير_فكس_فكسابي_بوش_تاج": "bumpver.vcs.VCSAPI.push_tag",
    "بومبفير_فكس_فكسابي_تاج": "bumpver.vcs.VCSAPI.tag",
    "بومبفير_فكس_فكسابي_جلب_ريموت": "bumpver.vcs.VCSAPI.get_remote",
    "بومبفير_فكس_فكسابي_ستاتوس": "bumpver.vcs.VCSAPI.status",
    "بومبفير_فكس_فكسابي_فيتش": "bumpver.vcs.VCSAPI.fetch",
    "بومبفير_فكس_فكسابي_كورينت_برانتش": "bumpver.vcs.VCSAPI.current_branch",
    "بومبفير_فكس_فكسابي_كوميت": "bumpver.vcs.VCSAPI.commit",
    "بومبفير_فكس_فكسابي_لس_تاجس": "bumpver.vcs.VCSAPI.ls_tags",
    "بومبفير_فكس_فكسابي_لس_تاجس_برانتش": "bumpver.vcs.VCSAPI.ls_tags_branch",
    "بومبفير_فكس_كوميت": "bumpver.vcs.commit",
    "بومبفير_فيرسيون_V_1_فيرسيون_معلومات": "bumpver.version.V1VersionInfo",
    "بومبفير_فيرسيون_V_1_كاليندار_معلومات": "bumpver.version.V1CalendarInfo",
    "بومبفير_فيرسيون_V_2_فيرسيون_معلومات": "bumpver.version.V2VersionInfo",
    "بومبفير_فيرسيون_V_2_كاليندار_معلومات": "bumpver.version.V2CalendarInfo",
    "بومبفير_فيرسيون_إلى_بيب_440": "bumpver.version.to_pep440",
    "بومبفير_فيرسيون_باتيرن_خطأ": "bumpver.version.PatternError",
    "بومبفير_فيرسيون_بارس_فيرسيون": "bumpver.version.parse_version",
    "بومبفير_فيرسيون_تاريخ_فروم_دوي": "bumpver.version.date_from_doy",
    "بومبفير_فيرسيون_كوارتير_فروم_شهر": "bumpver.version.quarter_from_month",
    "بومبفير_فيرسيون_هل_زيرو_فال": "bumpver.version.is_zero_val",
    "بومبفير_كلي_جلب_ديف": "bumpver.cli.get_diff",
    "بومبفير_كلي_جلب_لاتيست_فكس_فيرسيون_تاج": "bumpver.cli.get_latest_vcs_version_tag",
    "بومبفير_كلي_فيرسيون_خيارات": "bumpver.cli.version_options",
    "بومبفير_كلي_ينكر_ديسباتش": "bumpver.cli.incr_dispatch",
    "بومبفير_هوكس_شغّل": "bumpver.hooks.run",
    "بومبفير_وتيلس_ميمو": "bumpver.utils.memo",
    "بومبفير_وتيلس_نو": "bumpver.utils.now",
}

BUMPVER_CONSTS = {
    "بومبفير_إعداد_افتراضي_TAG_SCOPE": "bumpver.config.DEFAULT_TAG_SCOPE",
    "بومبفير_إعداد_افتراضي_TAG_ميساج": "bumpver.config.DEFAULT_TAG_MESSAGE",
    "بومبفير_إعداد_افتراضي_TOML_DOT_بومبفير_STR": "bumpver.config.DEFAULT_TOML_DOT_BUMPVER_STR",
    "بومبفير_إعداد_افتراضي_TOML_SETUP_PY_STR": "bumpver.config.DEFAULT_TOML_SETUP_PY_STR",
    "بومبفير_إعداد_افتراضي_TOML_بومبفير_STR": "bumpver.config.DEFAULT_TOML_BUMPVER_STR",
    "بومبفير_إعداد_افتراضي_TOML_بيبروجيكت_STR": "bumpver.config.DEFAULT_TOML_PYPROJECT_STR",
    "بومبفير_إعداد_افتراضي_TOML_بيكالفير_STR": "bumpver.config.DEFAULT_TOML_PYCALVER_STR",
    "بومبفير_إعداد_افتراضي_TOML_ريدم_MD_STR": "bumpver.config.DEFAULT_TOML_README_MD_STR",
    "بومبفير_إعداد_افتراضي_TOML_ريدم_RST_STR": "bumpver.config.DEFAULT_TOML_README_RST_STR",
    "بومبفير_إعداد_افتراضي_بومبفير_TOML_BASE_TMPL": "bumpver.config.DEFAULT_BUMPVER_TOML_BASE_TMPL",
    "بومبفير_إعداد_افتراضي_بيبروجيكت_TOML_BASE_TMPL": "bumpver.config.DEFAULT_PYPROJECT_TOML_BASE_TMPL",
    "بومبفير_إعداد_افتراضي_كوميت_ميساج": "bumpver.config.DEFAULT_COMMIT_MESSAGE",
    "بومبفير_إعداد_افتراضي_كونفيجبارسير_BASE_TMPL": "bumpver.config.DEFAULT_CONFIGPARSER_BASE_TMPL",
    "بومبفير_إعداد_افتراضي_كونفيجبارسير_SETUP_CFG_STR": "bumpver.config.DEFAULT_CONFIGPARSER_SETUP_CFG_STR",
    "بومبفير_إعداد_افتراضي_كونفيجبارسير_SETUP_PY_STR": "bumpver.config.DEFAULT_CONFIGPARSER_SETUP_PY_STR",
    "بومبفير_إعداد_افتراضي_كونفيجبارسير_ريدم_MD_STR": "bumpver.config.DEFAULT_CONFIGPARSER_README_MD_STR",
    "بومبفير_إعداد_افتراضي_كونفيجبارسير_ريدم_RST_STR": "bumpver.config.DEFAULT_CONFIGPARSER_README_RST_STR",
    "بومبفير_إعداد_تاج_سكوب_افتراضي": "bumpver.config.TagScope.DEFAULT",
    "بومبفير_إعداد_تاج_سكوب_برانتش": "bumpver.config.TagScope.BRANCH",
    "بومبفير_إعداد_تاج_سكوب_جلوبال": "bumpver.config.TagScope.GLOBAL",
    "بومبفير_بيسيكس_PY2": "bumpver.pysix.PY2",
    "بومبفير_ريجيكسفمت_URL_تيمبلات": "bumpver.regexfmt.URL_TEMPLATE",
    "بومبفير_سيتوبتولس_ف_65_فيرسيون_فيرسيون_باتيرن": "bumpver.setuptools_v65_version.VERSION_PATTERN",
    "بومبفير_ف_1_باتيرنس_بيكالفير_باتيرن": "bumpver.v1patterns.PYCALVER_PATTERN",
    "بومبفير_فكس_برانتش_باتيرن": "bumpver.vcs.BRANCH_PATTERN",
}

IMPORT_MODULES = ['bumpver', 'bumpver.cli', 'bumpver.config', 'bumpver.hooks', 'bumpver.parse', 'bumpver.patterns', 'bumpver.pysix', 'bumpver.regexfmt', 'bumpver.rewrite', 'bumpver.setuptools_v65_version', 'bumpver.utils', 'bumpver.v1patterns', 'bumpver.v1rewrite', 'bumpver.v1version', 'bumpver.v2patterns', 'bumpver.v2rewrite', 'bumpver.v2version', 'bumpver.vcs', 'bumpver.version']
IMPORT_CHECK = r"(?<![\w.])(?:bumpver)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

BUMPVER_HELP = [
    "# bumpver - مكتبة bumpver للغة APL",
]

_BUMPVER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _bumpver_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in BUMPVER_CONSTS:
        return BUMPVER_CONSTS[word]
    if word in BUMPVER_FUNCS:
        return BUMPVER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def BUMPVER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _BUMPVER_TOKEN.sub(_bumpver_replace, text)
