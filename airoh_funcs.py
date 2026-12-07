"""مولّد تلقائياً — مكتبة airoh لـ APL.

مكتبة airoh للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية airoh، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

AIROH_FUNCS = {
    "يروه_بروفينانك_بارس_ريكويريمينتس": "airoh.provenance.parse_requirements",
    "يروه_بروفينانك_جيت_معلومات": "airoh.provenance.git_info",
    "يروه_بروفينانك_ديسكريب_مسار": "airoh.provenance.describe_path",
    "يروه_بروفينانك_ريكويريمينت_اسم": "airoh.provenance.requirement_name",
    "يروه_بروفينانك_شا_256_ملف": "airoh.provenance.sha256_file",
    "يروه_داتالاد_بريفيتش_باتيرن": "airoh.datalad.prefetch_pattern",
    "يروه_داتالاد_حدّث_سوبداتاسيت": "airoh.datalad.update_subdataset",
    "يروه_داتالاد_حمّل_كنون_فيلوريس": "airoh.datalad.load_known_failures",
    "يروه_داتالاد_داتالاد_جلب": "airoh.datalad.datalad_get",
    "يروه_داتالاد_ساف_كنون_فيلوريس": "airoh.datalad.save_known_failures",
    "يروه_داتالاد_ينستال_سوبداتاسيت": "airoh.datalad.install_subdataset",
    "يروه_داتالاد_ينسور_داتاسيت": "airoh.datalad.ensure_dataset",
    "يروه_فيجوريس_اقرأ_بانيل_سيزيس": "airoh.figures.read_panel_sizes",
    "يروه_فيجوريس_اكتب_بانيل_سيزيس": "airoh.figures.write_panel_sizes",
    "يروه_فيجوريس_بانيل_حجم": "airoh.figures.panel_size",
    "يروه_فيريفي_إعداد_مفاتيح_ديكلاريد": "airoh.verify.config_keys_declared",
    "يروه_فيريفي_إعداد_مفاتيح_وسيد": "airoh.verify.config_keys_used",
    "يروه_فيريفي_باكتيكيد_ناميس": "airoh.verify.backticked_names",
    "يروه_فيريفي_بروجيكت": "airoh.verify.Project",
    "يروه_فيريفي_بروجيكت_اقرأ": "airoh.verify.Project.read",
    "يروه_فيريفي_بروجيكت_باسيناميس": "airoh.verify.Project.basenames",
    "يروه_فيريفي_بروجيكت_هل_يجنوريد": "airoh.verify.Project.is_ignored",
    "يروه_فيريفي_تاسك_ناميس": "airoh.verify.task_names",
    "يروه_فيريفي_تشيك_إعداد_مفاتيح": "airoh.verify.check_config_keys",
    "يروه_فيريفي_تشيك_بروفينانك": "airoh.verify.check_provenance",
    "يروه_فيريفي_تشيك_تاسك_قائمة": "airoh.verify.check_task_list",
    "يروه_فيريفي_تشيك_تراكيد_حجم": "airoh.verify.check_tracked_size",
    "يروه_فيريفي_تشيك_دوك_باثس": "airoh.verify.check_doc_paths",
    "يروه_فيريفي_تشيك_ديبيندينسيس": "airoh.verify.check_dependencies",
    "يروه_فيريفي_تشيك_كونتينت_مد": "airoh.verify.check_content_md",
    "يروه_فيريفي_تشيك_لينت": "airoh.verify.check_lint",
    "يروه_فيريفي_دوكومينتيد_تاسك_ناميس": "airoh.verify.documented_task_names",
    "يروه_فيريفي_شغّل_تشيكس": "airoh.verify.run_checks",
    "يروه_فيريفي_فيندينج": "airoh.verify.Finding",
    "يروه_فيريفي_نص_ليتيرالس": "airoh.verify.string_literals",
}

AIROH_CONSTS = {
    "يروه_بروفينانك_افتراضي_HASH_MAX_BYTES": "airoh.provenance.DEFAULT_HASH_MAX_BYTES",
    "يروه_فيجوريس_MM_PER_INCH": "airoh.figures.MM_PER_INCH",
    "يروه_فيجوريس_SVG_NS": "airoh.figures.SVG_NS",
    "يروه_فيجوريس_XLINK_HREF": "airoh.figures.XLINK_HREF",
    "يروه_فيريفي_FAIL": "airoh.verify.FAIL",
    "يروه_فيريفي_PASS": "airoh.verify.PASS",
    "يروه_فيريفي_SKIP": "airoh.verify.SKIP",
    "يروه_فيريفي_WARN": "airoh.verify.WARN",
    "يروه_فيريفي_افتراضي_MAX_تراكيد_BYTES": "airoh.verify.DEFAULT_MAX_TRACKED_BYTES",
}

IMPORT_MODULES = ['airoh', 'airoh.datalad', 'airoh.figures', 'airoh.provenance', 'airoh.verify']
IMPORT_CHECK = r"(?<![\w.])(?:airoh)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

AIROH_HELP = [
    "# airoh - مكتبة airoh للغة APL",
]

_AIROH_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _airoh_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in AIROH_CONSTS:
        return AIROH_CONSTS[word]
    if word in AIROH_FUNCS:
        return AIROH_FUNCS[word] + (open_paren or "")
    return match.group(0)


def AIROH_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _AIROH_TOKEN.sub(_airoh_replace, text)
