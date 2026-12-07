"""مولّد تلقائياً — مكتبة pytest_recording لـ APL.

مكتبة pytest_recording للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pytest_recording، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYTEST_RECORDING_FUNCS = {
    "بيتيست_ريكوردينج_بلوجين_بيتيست_ادهوكس": "pytest_recording.plugin.pytest_addhooks",
    "بيتيست_ريكوردينج_بلوجين_بيتيست_ادوبتيون": "pytest_recording.plugin.pytest_addoption",
    "بيتيست_ريكوردينج_بلوجين_بيتيست_كونفيجور": "pytest_recording.plugin.pytest_configure",
    "بيتيست_ريكوردينج_بلوجين_بيتيست_ونكونفيجور": "pytest_recording.plugin.pytest_unconfigure",
    "بيتيست_ريكوردينج_بلوجين_جلب_افتراضي_كاسيت_اسم": "pytest_recording.plugin.get_default_cassette_name",
    "بيتيست_ريكوردينج_فاليداتيون_فاليدات_بلوك_نيتورك_مارك": "pytest_recording.validation.validate_block_network_mark",
    "بيتيست_ريكوردينج_نيتورك_إلى_نص": "pytest_recording.network.to_string",
    "بيتيست_ريكوردينج_نيتورك_بلوك": "pytest_recording.network.block",
    "بيتيست_ريكوردينج_نيتورك_بلوك_بيكورل": "pytest_recording.network.block_pycurl",
    "بيتيست_ريكوردينج_نيتورك_بلوك_سوكيت": "pytest_recording.network.block_socket",
    "بيتيست_ريكوردينج_نيتورك_بلوكينج_كونتيكست": "pytest_recording.network.blocking_context",
    "بيتيست_ريكوردينج_نيتورك_بي_كورل_غلاف": "pytest_recording.network.PyCurlWrapper",
    "بيتيست_ريكوردينج_نيتورك_تشيك_بيكورل_ينستاليد": "pytest_recording.network.check_pycurl_installed",
    "بيتيست_ريكوردينج_نيتورك_ماك_سوكيتبير_جوارد": "pytest_recording.network.make_socketpair_guard",
    "بيتيست_ريكوردينج_نيتورك_ماك_نيتورك_جوارد": "pytest_recording.network.make_network_guard",
    "بيتيست_ريكوردينج_نيتورك_نيتورك_ديسابليد_خطأ": "pytest_recording.network.network_disabled_error",
    "بيتيست_ريكوردينج_نيتورك_هل_بريفات_يب": "pytest_recording.network.is_private_ip",
    "بيتيست_ريكوردينج_نيتورك_هل_هوست_الويد": "pytest_recording.network.is_host_allowed",
    "بيتيست_ريكوردينج_نيتورك_هل_هوست_ين_الويد_هوستس": "pytest_recording.network.is_host_in_allowed_hosts",
    "بيتيست_ريكوردينج_نيتورك_ونبلوك": "pytest_recording.network.unblock",
    "بيتيست_ريكوردينج_نيتورك_ونبلوك_بيكورل": "pytest_recording.network.unblock_pycurl",
    "بيتيست_ريكوردينج_نيتورك_ونبلوك_سوكيت": "pytest_recording.network.unblock_socket",
    "بيتيست_ريكوردينج_هوكس_بيتيست_ريكوردينج_كونفيجور": "pytest_recording.hooks.pytest_recording_configure",
    "بيتيست_ريكوردينج_وتيلس_فريد": "pytest_recording.utils.unique",
    "بيتيست_ريكوردينج_وتيلس_ميرج_كوارجس": "pytest_recording.utils.merge_kwargs",
    "بيتيست_ريكوردينج_وتيلس_ونباك": "pytest_recording.utils.unpack",
}

PYTEST_RECORDING_CONSTS = {
    "بيتيست_ريكوردينج_بلوجين_TYPE_تشيكينج": "pytest_recording.plugin.TYPE_CHECKING",
    "بيتيست_ريكوردينج_هوكس_TYPE_تشيكينج": "pytest_recording.hooks.TYPE_CHECKING",
}

IMPORT_MODULES = ['pytest_recording', 'pytest_recording.hooks', 'pytest_recording.network', 'pytest_recording.plugin', 'pytest_recording.utils', 'pytest_recording.validation']
IMPORT_CHECK = r"(?<![\w.])(?:pytest_recording)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYTEST_RECORDING_HELP = [
    "# pytest_recording - مكتبة pytest_recording للغة APL",
]

_PYTEST_RECORDING_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pytest_recording_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYTEST_RECORDING_CONSTS:
        return PYTEST_RECORDING_CONSTS[word]
    if word in PYTEST_RECORDING_FUNCS:
        return PYTEST_RECORDING_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYTEST_RECORDING_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYTEST_RECORDING_TOKEN.sub(_pytest_recording_replace, text)
