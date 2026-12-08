"""مولّد تلقائياً — مكتبة whatsapp_evie لـ APL.

مكتبة scripts للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية scripts، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

WHATSAPP_EVIE_FUNCS = {
    "سكريبتس_بويلد_اند_بوبليش_إنشاء_وبفوسكاتيد_باكاج": "scripts.build_and_publish.create_obfuscated_package",
    "سكريبتس_بويلد_اند_بوبليش_بويلد_باكاج": "scripts.build_and_publish.build_package",
    "سكريبتس_بويلد_اند_بوبليش_تشيك_باكاج": "scripts.build_and_publish.check_package",
    "سكريبتس_بويلد_اند_بوبليش_شغّل_تيستس": "scripts.build_and_publish.run_tests",
    "سكريبتس_بويلد_اند_بوبليش_شغّل_كواليتي_تشيكس": "scripts.build_and_publish.run_quality_checks",
    "سكريبتس_بويلد_اند_بوبليش_شغّل_كوماند": "scripts.build_and_publish.run_command",
    "سكريبتس_بويلد_اند_بوبليش_كلين_بويلد_ارتيفاكتس": "scripts.build_and_publish.clean_build_artifacts",
    "سكريبتس_بويلد_اند_بوبليش_مين": "scripts.build_and_publish.main",
    "سكريبتس_بويلد_اند_بوبليش_وبلود_إلى_بيبي": "scripts.build_and_publish.upload_to_pypi",
    "سكريبتس_بويلد_اند_بوبليش_وبلود_إلى_تيست_بيبي": "scripts.build_and_publish.upload_to_test_pypi",
    "سكريبتس_بويلد_وبفوسكاتيد_إنشاء_وبفوسكاتيد_باكاج": "scripts.build_obfuscated.create_obfuscated_package",
    "سكريبتس_بويلد_وبفوسكاتيد_إنشاء_وبفوسكاتيد_ينيت": "scripts.build_obfuscated.create_obfuscated_init",
    "سكريبتس_بويلد_وبفوسكاتيد_بويلد_وبفوسكاتيد_باكاج": "scripts.build_obfuscated.build_obfuscated_package",
    "سكريبتس_بويلد_وبفوسكاتيد_حدّث_سيتوب_فور_وبفوسكاتيد": "scripts.build_obfuscated.update_setup_for_obfuscated",
    "سكريبتس_بويلد_وبفوسكاتيد_شغّل_كوماند": "scripts.build_obfuscated.run_command",
    "سكريبتس_بويلد_وبفوسكاتيد_كلين_وبفوسكاتيد_ارتيفاكتس": "scripts.build_obfuscated.clean_obfuscated_artifacts",
    "سكريبتس_بويلد_وبفوسكاتيد_مين": "scripts.build_obfuscated.main",
    "سكريبتس_حدّث_لاندينج_إحصاءات_مين": "scripts.update_landing_stats.main",
    "سكريبتس_ديبلوي_إلى_بيبي_بويلد_باكاج": "scripts.deploy_to_pypi.build_package",
    "سكريبتس_ديبلوي_إلى_بيبي_تشيك_باكاج": "scripts.deploy_to_pypi.check_package",
    "سكريبتس_ديبلوي_إلى_بيبي_جيت_أضف_كوميت_بوش": "scripts.deploy_to_pypi.git_add_commit_push",
    "سكريبتس_ديبلوي_إلى_بيبي_سيتوب_بيبي_توكين": "scripts.deploy_to_pypi.setup_pypi_token",
    "سكريبتس_ديبلوي_إلى_بيبي_شغّل_تيستس": "scripts.deploy_to_pypi.run_tests",
    "سكريبتس_ديبلوي_إلى_بيبي_شغّل_كوماند": "scripts.deploy_to_pypi.run_command",
    "سكريبتس_ديبلوي_إلى_بيبي_كلين_بويلد_ارتيفاكتس": "scripts.deploy_to_pypi.clean_build_artifacts",
    "سكريبتس_ديبلوي_إلى_بيبي_مين": "scripts.deploy_to_pypi.main",
    "سكريبتس_ديبلوي_إلى_بيبي_وبلود_إلى_بيبي": "scripts.deploy_to_pypi.upload_to_pypi",
    "سكريبتس_ديبلوي_سيمبل_بويلد_باكاج": "scripts.deploy_simple.build_package",
    "سكريبتس_ديبلوي_سيمبل_تشيك_باكاج": "scripts.deploy_simple.check_package",
    "سكريبتس_ديبلوي_سيمبل_جيت_أضف_كوميت_بوش": "scripts.deploy_simple.git_add_commit_push",
    "سكريبتس_ديبلوي_سيمبل_شغّل_تيستس": "scripts.deploy_simple.run_tests",
    "سكريبتس_ديبلوي_سيمبل_شغّل_كوماند": "scripts.deploy_simple.run_command",
    "سكريبتس_ديبلوي_سيمبل_كلين_بويلد_ارتيفاكتس": "scripts.deploy_simple.clean_build_artifacts",
    "سكريبتس_ديبلوي_سيمبل_مين": "scripts.deploy_simple.main",
    "سكريبتس_ديبلوي_سيمبل_وبلود_إلى_بيبي": "scripts.deploy_simple.upload_to_pypi",
    "سكريبتس_سيتوب_ديف_ينف_تشيك_بيثون_فيرسيون": "scripts.setup_dev_env.check_python_version",
    "سكريبتس_سيتوب_ديف_ينف_سيتوب_بر_كوميت": "scripts.setup_dev_env.setup_pre_commit",
    "سكريبتس_سيتوب_ديف_ينف_شغّل_تيستس": "scripts.setup_dev_env.run_tests",
    "سكريبتس_سيتوب_ديف_ينف_شغّل_كوماند": "scripts.setup_dev_env.run_command",
    "سكريبتس_سيتوب_ديف_ينف_فيريفي_ينستالاتيون": "scripts.setup_dev_env.verify_installation",
    "سكريبتس_سيتوب_ديف_ينف_مين": "scripts.setup_dev_env.main",
    "سكريبتس_سيتوب_ديف_ينف_ينستال_ديبيندينسيس": "scripts.setup_dev_env.install_dependencies",
}

WHATSAPP_EVIE_CONSTS = {
}

IMPORT_MODULES = ['scripts', 'scripts.build_and_publish', 'scripts.build_obfuscated', 'scripts.deploy_simple', 'scripts.deploy_to_pypi', 'scripts.setup_dev_env', 'scripts.update_landing_stats']
IMPORT_CHECK = r"(?<![\w.])(?:scripts)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

WHATSAPP_EVIE_HELP = [
    "# whatsapp_evie - مكتبة scripts للغة APL",
]

_WHATSAPP_EVIE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _whatsapp_evie_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in WHATSAPP_EVIE_CONSTS:
        return WHATSAPP_EVIE_CONSTS[word]
    if word in WHATSAPP_EVIE_FUNCS:
        return WHATSAPP_EVIE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def WHATSAPP_EVIE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _WHATSAPP_EVIE_TOKEN.sub(_whatsapp_evie_replace, text)
