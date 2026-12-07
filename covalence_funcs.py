"""مولّد تلقائياً — مكتبة covalence لـ APL.

مكتبة covalence للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية covalence، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

COVALENCE_FUNCS = {
    "كوفالينك_إعداد_إعداد_دير": "covalence.config.config_dir",
    "كوفالينك_إعداد_اقرأ": "covalence.config.read",
    "كوفالينك_إعداد_اقرأ_ريكويريد": "covalence.config.read_required",
    "كوفالينك_إعداد_بارس": "covalence.config.parse",
    "كوفالينك_إعداد_بيانات_دير": "covalence.config.data_dir",
    "كوفالينك_إعداد_حالة_دير": "covalence.config.state_dir",
    "كوفالينك_إعداد_ذاكرة_مؤقتة_دير": "covalence.config.cache_dir",
    "كوفالينك_إعداد_رونتيم_دير": "covalence.config.runtime_dir",
    "كوفالينك_بلوب": "covalence.Blob",
    "كوفالينك_بلوب_اقرأ_كل": "covalence.Blob.read_all",
    "كوفالينك_بلوب_اقرأ_مدى": "covalence.Blob.read_range",
    "كوفالينك_بلوب_حجم": "covalence.Blob.size",
    "كوفالينك_بلوب_شريحة": "covalence.Blob.slice",
    "كوفالينك_بلوب_فاكت": "covalence.Blob.fact",
    "كوفالينك_بلوب_فاكت_2": "covalence.BlobFact",
    "كوفالينك_بلوب_فاكت_قيمة": "covalence.BlobFact.value",
    "كوفالينك_بلوب_فاكت_من": "covalence.BlobFact.of",
    "كوفالينك_خطأ": "covalence.Error",
    "كوفالينك_ديجيست_اكومولاتور": "covalence.DigestAccumulator",
    "كوفالينك_ديجيست_اكومولاتور_حدّث": "covalence.DigestAccumulator.update",
    "كوفالينك_ديجيست_اكومولاتور_فينيش": "covalence.DigestAccumulator.finish",
    "كوفالينك_ديجيست_فيليوبج": "covalence.digest_fileobj",
    "كوفالينك_ديجيست_نتيجة": "covalence.DigestResult",
    "كوفالينك_ستور_خطأ": "covalence.StoreError",
    "كوفالينك_سيد": "covalence.Cid",
    "كوفالينك_سيد_إلى_راو": "covalence.Cid.to_raw",
    "كوفالينك_سيد_فروم_أجزاء": "covalence.Cid.from_parts",
    "كوفالينك_سيد_فروم_بايتات": "covalence.Cid.from_bytes",
    "كوفالينك_سيد_فروم_نص": "covalence.Cid.from_text",
    "كوفالينك_سيد_من": "covalence.Cid.of",
    "كوفالينك_سيد_من_فيليوبج": "covalence.Cid.of_fileobj",
    "كوفالينك_سيد_من_ملف": "covalence.Cid.of_file",
    "كوفالينك_فاكت": "covalence.Fact",
    "كوفالينك_فاكت_قيمة": "covalence.Fact.value",
    "كوفالينك_قيمة": "covalence.Value",
    "كوفالينك_قيمة_إلى_جسون": "covalence.Value.to_json",
    "كوفالينك_قيمة_إلى_ناتيف": "covalence.Value.to_native",
    "كوفالينك_قيمة_ديكود": "covalence.Value.decode",
    "كوفالينك_قيمة_سيد": "covalence.Value.cid",
    "كوفالينك_قيمة_فروم_جسون": "covalence.Value.from_json",
    "كوفالينك_قيمة_لينكس": "covalence.Value.links",
    "كوفالينك_قيمة_ينكود": "covalence.Value.encode",
    "كوفالينك_كاس": "covalence.Cas",
    "كوفالينك_كاس_إحصاءات": "covalence.Cas.stats",
    "كوفالينك_كاس_بوت": "covalence.Cas.put",
    "كوفالينك_كاس_بوت_فروم": "covalence.Cas.put_from",
    "كوفالينك_كاس_بوت_فيليوبج": "covalence.Cas.put_fileobj",
    "كوفالينك_كاس_بوت_قيمة": "covalence.Cas.put_value",
    "كوفالينك_كاس_بوت_كثير": "covalence.Cas.put_many",
    "كوفالينك_كاس_بوت_ملف": "covalence.Cas.put_file",
    "كوفالينك_كاس_جلب": "covalence.Cas.get",
    "كوفالينك_كاس_جلب_إلى": "covalence.Cas.get_to",
    "كوفالينك_كاس_جلب_فاكت": "covalence.Cas.get_fact",
    "كوفالينك_كاس_جلب_مدى": "covalence.Cas.get_range",
    "كوفالينك_كاس_جلب_مدى_ونتشيكيد": "covalence.Cas.get_range_unchecked",
    "كوفالينك_كاس_جلب_ملف": "covalence.Cas.get_file",
    "كوفالينك_كاس_حجم": "covalence.Cas.size",
    "كوفالينك_كاس_حجم_ونتشيكيد": "covalence.Cas.size_unchecked",
    "كوفالينك_كاس_سقليت": "covalence.Cas.sqlite",
    "كوفالينك_كاس_كف": "covalence.Cas.kv",
    "كوفالينك_كاس_معلومات": "covalence.Cas.info",
    "كوفالينك_كاس_ميسينج": "covalence.Cas.missing",
    "كوفالينك_كاس_ميموري": "covalence.Cas.memory",
    "كوفالينك_كاس_يملك": "covalence.Cas.has",
    "كوفالينك_كف": "covalence.Kv",
    "كوفالينك_كف_بوت": "covalence.Kv.put",
    "كوفالينك_كف_جلب": "covalence.Kv.get",
    "كوفالينك_كف_س_3": "covalence.Kv.s3",
    "كوفالينك_كف_ميموري": "covalence.Kv.memory",
    "كوفالينك_كف_يكسيستس": "covalence.Kv.exists",
    "كوفالينك_كوديك": "covalence.Codec",
    "كوفالينك_كوديك_فروم_كود": "covalence.Codec.from_code",
    "كوفالينك_هاش": "covalence.Hash",
    "كوفالينك_هاش_فروم_كود": "covalence.Hash.from_code",
    "كوفالينك_ونسوبورتيد_خطأ": "covalence.UnsupportedError",
    "كوفالينك_ينتيجريتي_خطأ": "covalence.IntegrityError",
}

COVALENCE_CONSTS = {
}

IMPORT_MODULES = ['covalence', 'covalence.config']
IMPORT_CHECK = r"(?<![\w.])(?:covalence)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

COVALENCE_HELP = [
    "# covalence - مكتبة covalence للغة APL",
]

_COVALENCE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _covalence_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in COVALENCE_CONSTS:
        return COVALENCE_CONSTS[word]
    if word in COVALENCE_FUNCS:
        return COVALENCE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def COVALENCE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _COVALENCE_TOKEN.sub(_covalence_replace, text)
