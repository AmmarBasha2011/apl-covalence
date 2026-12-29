Last updated: 2026-12-07

# مكتبة covalence للغة APL

مكتبة covalence للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `covalence`.

## التثبيت

```
عمار مكتبة تحميل covalence
```

أو من داخل مشروعك:

```apl
استورد covalence
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `covalence`، فلازم تكون متسطبة:

```
pip install covalence
```

## الكلمات اللي بتضيفها

**76 عنصراً عربياً** (الدوال: 76، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `كوفالينك_إعداد_إعداد_دير` | `covalence.config.config_dir` | دالة |
| `كوفالينك_إعداد_اقرأ` | `covalence.config.read` | دالة |
| `كوفالينك_إعداد_اقرأ_ريكويريد` | `covalence.config.read_required` | دالة |
| `كوفالينك_إعداد_بارس` | `covalence.config.parse` | دالة |
| `كوفالينك_إعداد_بيانات_دير` | `covalence.config.data_dir` | دالة |
| `كوفالينك_إعداد_حالة_دير` | `covalence.config.state_dir` | دالة |
| `كوفالينك_إعداد_ذاكرة_مؤقتة_دير` | `covalence.config.cache_dir` | دالة |
| `كوفالينك_إعداد_رونتيم_دير` | `covalence.config.runtime_dir` | دالة |
| `كوفالينك_بلوب` | `covalence.Blob` | دالة |
| `كوفالينك_بلوب_اقرأ_كل` | `covalence.Blob.read_all` | دالة |
| `كوفالينك_بلوب_اقرأ_مدى` | `covalence.Blob.read_range` | دالة |
| `كوفالينك_بلوب_حجم` | `covalence.Blob.size` | دالة |
| `كوفالينك_بلوب_شريحة` | `covalence.Blob.slice` | دالة |
| `كوفالينك_بلوب_فاكت` | `covalence.Blob.fact` | دالة |
| `كوفالينك_بلوب_فاكت_2` | `covalence.BlobFact` | دالة |
| `كوفالينك_بلوب_فاكت_قيمة` | `covalence.BlobFact.value` | دالة |
| `كوفالينك_بلوب_فاكت_من` | `covalence.BlobFact.of` | دالة |
| `كوفالينك_خطأ` | `covalence.Error` | دالة |
| `كوفالينك_ديجيست_اكومولاتور` | `covalence.DigestAccumulator` | دالة |
| `كوفالينك_ديجيست_اكومولاتور_حدّث` | `covalence.DigestAccumulator.update` | دالة |
| `كوفالينك_ديجيست_اكومولاتور_فينيش` | `covalence.DigestAccumulator.finish` | دالة |
| `كوفالينك_ديجيست_فيليوبج` | `covalence.digest_fileobj` | دالة |
| `كوفالينك_ديجيست_نتيجة` | `covalence.DigestResult` | دالة |
| `كوفالينك_ستور_خطأ` | `covalence.StoreError` | دالة |
| `كوفالينك_سيد` | `covalence.Cid` | دالة |
| `كوفالينك_سيد_إلى_راو` | `covalence.Cid.to_raw` | دالة |
| `كوفالينك_سيد_فروم_أجزاء` | `covalence.Cid.from_parts` | دالة |
| `كوفالينك_سيد_فروم_بايتات` | `covalence.Cid.from_bytes` | دالة |
| `كوفالينك_سيد_فروم_نص` | `covalence.Cid.from_text` | دالة |
| `كوفالينك_سيد_من` | `covalence.Cid.of` | دالة |
| `كوفالينك_سيد_من_فيليوبج` | `covalence.Cid.of_fileobj` | دالة |
| `كوفالينك_سيد_من_ملف` | `covalence.Cid.of_file` | دالة |
| `كوفالينك_فاكت` | `covalence.Fact` | دالة |
| `كوفالينك_فاكت_قيمة` | `covalence.Fact.value` | دالة |
| `كوفالينك_قيمة` | `covalence.Value` | دالة |
| `كوفالينك_قيمة_إلى_جسون` | `covalence.Value.to_json` | دالة |
| `كوفالينك_قيمة_إلى_ناتيف` | `covalence.Value.to_native` | دالة |
| `كوفالينك_قيمة_ديكود` | `covalence.Value.decode` | دالة |
| `كوفالينك_قيمة_سيد` | `covalence.Value.cid` | دالة |
| `كوفالينك_قيمة_فروم_جسون` | `covalence.Value.from_json` | دالة |
| `كوفالينك_قيمة_لينكس` | `covalence.Value.links` | دالة |
| `كوفالينك_قيمة_ينكود` | `covalence.Value.encode` | دالة |
| `كوفالينك_كاس` | `covalence.Cas` | دالة |
| `كوفالينك_كاس_إحصاءات` | `covalence.Cas.stats` | دالة |
| `كوفالينك_كاس_بوت` | `covalence.Cas.put` | دالة |
| `كوفالينك_كاس_بوت_فروم` | `covalence.Cas.put_from` | دالة |
| `كوفالينك_كاس_بوت_فيليوبج` | `covalence.Cas.put_fileobj` | دالة |
| `كوفالينك_كاس_بوت_قيمة` | `covalence.Cas.put_value` | دالة |
| `كوفالينك_كاس_بوت_كثير` | `covalence.Cas.put_many` | دالة |
| `كوفالينك_كاس_بوت_ملف` | `covalence.Cas.put_file` | دالة |
| `كوفالينك_كاس_جلب` | `covalence.Cas.get` | دالة |
| `كوفالينك_كاس_جلب_إلى` | `covalence.Cas.get_to` | دالة |
| `كوفالينك_كاس_جلب_فاكت` | `covalence.Cas.get_fact` | دالة |
| `كوفالينك_كاس_جلب_مدى` | `covalence.Cas.get_range` | دالة |
| `كوفالينك_كاس_جلب_مدى_ونتشيكيد` | `covalence.Cas.get_range_unchecked` | دالة |
| `كوفالينك_كاس_جلب_ملف` | `covalence.Cas.get_file` | دالة |
| `كوفالينك_كاس_حجم` | `covalence.Cas.size` | دالة |
| `كوفالينك_كاس_حجم_ونتشيكيد` | `covalence.Cas.size_unchecked` | دالة |
| `كوفالينك_كاس_سقليت` | `covalence.Cas.sqlite` | دالة |
| `كوفالينك_كاس_كف` | `covalence.Cas.kv` | دالة |
| `كوفالينك_كاس_معلومات` | `covalence.Cas.info` | دالة |
| `كوفالينك_كاس_ميسينج` | `covalence.Cas.missing` | دالة |
| `كوفالينك_كاس_ميموري` | `covalence.Cas.memory` | دالة |
| `كوفالينك_كاس_يملك` | `covalence.Cas.has` | دالة |
| `كوفالينك_كف` | `covalence.Kv` | دالة |
| `كوفالينك_كف_بوت` | `covalence.Kv.put` | دالة |
| `كوفالينك_كف_جلب` | `covalence.Kv.get` | دالة |
| `كوفالينك_كف_س_3` | `covalence.Kv.s3` | دالة |
| `كوفالينك_كف_ميموري` | `covalence.Kv.memory` | دالة |
| `كوفالينك_كف_يكسيستس` | `covalence.Kv.exists` | دالة |
| `كوفالينك_كوديك` | `covalence.Codec` | دالة |
| `كوفالينك_كوديك_فروم_كود` | `covalence.Codec.from_code` | دالة |
| `كوفالينك_هاش` | `covalence.Hash` | دالة |
| `كوفالينك_هاش_فروم_كود` | `covalence.Hash.from_code` | دالة |
| `كوفالينك_ونسوبورتيد_خطأ` | `covalence.UnsupportedError` | دالة |
| `كوفالينك_ينتيجريتي_خطأ` | `covalence.IntegrityError` | دالة |
