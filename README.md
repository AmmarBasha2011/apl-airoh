Last updated: 2026-12-07

# مكتبة airoh للغة APL

مكتبة airoh للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `airoh`.

## التثبيت

```
عمار مكتبة تحميل airoh
```

أو من داخل مشروعك:

```apl
استورد airoh
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `airoh`، فلازم تكون متسطبة:

```
pip install airoh
```

## الكلمات اللي بتضيفها

**44 عنصراً عربياً** (الدوال: 35، الثوابت: 9).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `يروه_بروفينانك_بارس_ريكويريمينتس` | `airoh.provenance.parse_requirements` | دالة |
| `يروه_بروفينانك_جيت_معلومات` | `airoh.provenance.git_info` | دالة |
| `يروه_بروفينانك_ديسكريب_مسار` | `airoh.provenance.describe_path` | دالة |
| `يروه_بروفينانك_ريكويريمينت_اسم` | `airoh.provenance.requirement_name` | دالة |
| `يروه_بروفينانك_شا_256_ملف` | `airoh.provenance.sha256_file` | دالة |
| `يروه_داتالاد_بريفيتش_باتيرن` | `airoh.datalad.prefetch_pattern` | دالة |
| `يروه_داتالاد_حدّث_سوبداتاسيت` | `airoh.datalad.update_subdataset` | دالة |
| `يروه_داتالاد_حمّل_كنون_فيلوريس` | `airoh.datalad.load_known_failures` | دالة |
| `يروه_داتالاد_داتالاد_جلب` | `airoh.datalad.datalad_get` | دالة |
| `يروه_داتالاد_ساف_كنون_فيلوريس` | `airoh.datalad.save_known_failures` | دالة |
| `يروه_داتالاد_ينستال_سوبداتاسيت` | `airoh.datalad.install_subdataset` | دالة |
| `يروه_داتالاد_ينسور_داتاسيت` | `airoh.datalad.ensure_dataset` | دالة |
| `يروه_فيجوريس_اقرأ_بانيل_سيزيس` | `airoh.figures.read_panel_sizes` | دالة |
| `يروه_فيجوريس_اكتب_بانيل_سيزيس` | `airoh.figures.write_panel_sizes` | دالة |
| `يروه_فيجوريس_بانيل_حجم` | `airoh.figures.panel_size` | دالة |
| `يروه_فيريفي_إعداد_مفاتيح_ديكلاريد` | `airoh.verify.config_keys_declared` | دالة |
| `يروه_فيريفي_إعداد_مفاتيح_وسيد` | `airoh.verify.config_keys_used` | دالة |
| `يروه_فيريفي_باكتيكيد_ناميس` | `airoh.verify.backticked_names` | دالة |
| `يروه_فيريفي_بروجيكت` | `airoh.verify.Project` | دالة |
| `يروه_فيريفي_بروجيكت_اقرأ` | `airoh.verify.Project.read` | دالة |
| `يروه_فيريفي_بروجيكت_باسيناميس` | `airoh.verify.Project.basenames` | دالة |
| `يروه_فيريفي_بروجيكت_هل_يجنوريد` | `airoh.verify.Project.is_ignored` | دالة |
| `يروه_فيريفي_تاسك_ناميس` | `airoh.verify.task_names` | دالة |
| `يروه_فيريفي_تشيك_إعداد_مفاتيح` | `airoh.verify.check_config_keys` | دالة |
| `يروه_فيريفي_تشيك_بروفينانك` | `airoh.verify.check_provenance` | دالة |
| `يروه_فيريفي_تشيك_تاسك_قائمة` | `airoh.verify.check_task_list` | دالة |
| `يروه_فيريفي_تشيك_تراكيد_حجم` | `airoh.verify.check_tracked_size` | دالة |
| `يروه_فيريفي_تشيك_دوك_باثس` | `airoh.verify.check_doc_paths` | دالة |
| `يروه_فيريفي_تشيك_ديبيندينسيس` | `airoh.verify.check_dependencies` | دالة |
| `يروه_فيريفي_تشيك_كونتينت_مد` | `airoh.verify.check_content_md` | دالة |
| `يروه_فيريفي_تشيك_لينت` | `airoh.verify.check_lint` | دالة |
| `يروه_فيريفي_دوكومينتيد_تاسك_ناميس` | `airoh.verify.documented_task_names` | دالة |
| `يروه_فيريفي_شغّل_تشيكس` | `airoh.verify.run_checks` | دالة |
| `يروه_فيريفي_فيندينج` | `airoh.verify.Finding` | دالة |
| `يروه_فيريفي_نص_ليتيرالس` | `airoh.verify.string_literals` | دالة |
| `يروه_بروفينانك_افتراضي_HASH_MAX_BYTES` | `airoh.provenance.DEFAULT_HASH_MAX_BYTES` | ثابت |
| `يروه_فيجوريس_MM_PER_INCH` | `airoh.figures.MM_PER_INCH` | ثابت |
| `يروه_فيجوريس_SVG_NS` | `airoh.figures.SVG_NS` | ثابت |
| `يروه_فيجوريس_XLINK_HREF` | `airoh.figures.XLINK_HREF` | ثابت |
| `يروه_فيريفي_FAIL` | `airoh.verify.FAIL` | ثابت |
| `يروه_فيريفي_PASS` | `airoh.verify.PASS` | ثابت |
| `يروه_فيريفي_SKIP` | `airoh.verify.SKIP` | ثابت |
| `يروه_فيريفي_WARN` | `airoh.verify.WARN` | ثابت |
| `يروه_فيريفي_افتراضي_MAX_تراكيد_BYTES` | `airoh.verify.DEFAULT_MAX_TRACKED_BYTES` | ثابت |
