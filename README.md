Last updated: 2026-12-08

# مكتبة whatsapp_evie للغة APL

مكتبة scripts للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `scripts`.

## التثبيت

```
عمار مكتبة تحميل whatsapp_evie
```

أو من داخل مشروعك:

```apl
استورد scripts
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `scripts`، فلازم تكون متسطبة:

```
pip install whatsapp-evie
```

## الكلمات اللي بتضيفها

**42 عنصراً عربياً** (الدوال: 42، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `سكريبتس_بويلد_اند_بوبليش_إنشاء_وبفوسكاتيد_باكاج` | `scripts.build_and_publish.create_obfuscated_package` | دالة |
| `سكريبتس_بويلد_اند_بوبليش_بويلد_باكاج` | `scripts.build_and_publish.build_package` | دالة |
| `سكريبتس_بويلد_اند_بوبليش_تشيك_باكاج` | `scripts.build_and_publish.check_package` | دالة |
| `سكريبتس_بويلد_اند_بوبليش_شغّل_تيستس` | `scripts.build_and_publish.run_tests` | دالة |
| `سكريبتس_بويلد_اند_بوبليش_شغّل_كواليتي_تشيكس` | `scripts.build_and_publish.run_quality_checks` | دالة |
| `سكريبتس_بويلد_اند_بوبليش_شغّل_كوماند` | `scripts.build_and_publish.run_command` | دالة |
| `سكريبتس_بويلد_اند_بوبليش_كلين_بويلد_ارتيفاكتس` | `scripts.build_and_publish.clean_build_artifacts` | دالة |
| `سكريبتس_بويلد_اند_بوبليش_مين` | `scripts.build_and_publish.main` | دالة |
| `سكريبتس_بويلد_اند_بوبليش_وبلود_إلى_بيبي` | `scripts.build_and_publish.upload_to_pypi` | دالة |
| `سكريبتس_بويلد_اند_بوبليش_وبلود_إلى_تيست_بيبي` | `scripts.build_and_publish.upload_to_test_pypi` | دالة |
| `سكريبتس_بويلد_وبفوسكاتيد_إنشاء_وبفوسكاتيد_باكاج` | `scripts.build_obfuscated.create_obfuscated_package` | دالة |
| `سكريبتس_بويلد_وبفوسكاتيد_إنشاء_وبفوسكاتيد_ينيت` | `scripts.build_obfuscated.create_obfuscated_init` | دالة |
| `سكريبتس_بويلد_وبفوسكاتيد_بويلد_وبفوسكاتيد_باكاج` | `scripts.build_obfuscated.build_obfuscated_package` | دالة |
| `سكريبتس_بويلد_وبفوسكاتيد_حدّث_سيتوب_فور_وبفوسكاتيد` | `scripts.build_obfuscated.update_setup_for_obfuscated` | دالة |
| `سكريبتس_بويلد_وبفوسكاتيد_شغّل_كوماند` | `scripts.build_obfuscated.run_command` | دالة |
| `سكريبتس_بويلد_وبفوسكاتيد_كلين_وبفوسكاتيد_ارتيفاكتس` | `scripts.build_obfuscated.clean_obfuscated_artifacts` | دالة |
| `سكريبتس_بويلد_وبفوسكاتيد_مين` | `scripts.build_obfuscated.main` | دالة |
| `سكريبتس_حدّث_لاندينج_إحصاءات_مين` | `scripts.update_landing_stats.main` | دالة |
| `سكريبتس_ديبلوي_إلى_بيبي_بويلد_باكاج` | `scripts.deploy_to_pypi.build_package` | دالة |
| `سكريبتس_ديبلوي_إلى_بيبي_تشيك_باكاج` | `scripts.deploy_to_pypi.check_package` | دالة |
| `سكريبتس_ديبلوي_إلى_بيبي_جيت_أضف_كوميت_بوش` | `scripts.deploy_to_pypi.git_add_commit_push` | دالة |
| `سكريبتس_ديبلوي_إلى_بيبي_سيتوب_بيبي_توكين` | `scripts.deploy_to_pypi.setup_pypi_token` | دالة |
| `سكريبتس_ديبلوي_إلى_بيبي_شغّل_تيستس` | `scripts.deploy_to_pypi.run_tests` | دالة |
| `سكريبتس_ديبلوي_إلى_بيبي_شغّل_كوماند` | `scripts.deploy_to_pypi.run_command` | دالة |
| `سكريبتس_ديبلوي_إلى_بيبي_كلين_بويلد_ارتيفاكتس` | `scripts.deploy_to_pypi.clean_build_artifacts` | دالة |
| `سكريبتس_ديبلوي_إلى_بيبي_مين` | `scripts.deploy_to_pypi.main` | دالة |
| `سكريبتس_ديبلوي_إلى_بيبي_وبلود_إلى_بيبي` | `scripts.deploy_to_pypi.upload_to_pypi` | دالة |
| `سكريبتس_ديبلوي_سيمبل_بويلد_باكاج` | `scripts.deploy_simple.build_package` | دالة |
| `سكريبتس_ديبلوي_سيمبل_تشيك_باكاج` | `scripts.deploy_simple.check_package` | دالة |
| `سكريبتس_ديبلوي_سيمبل_جيت_أضف_كوميت_بوش` | `scripts.deploy_simple.git_add_commit_push` | دالة |
| `سكريبتس_ديبلوي_سيمبل_شغّل_تيستس` | `scripts.deploy_simple.run_tests` | دالة |
| `سكريبتس_ديبلوي_سيمبل_شغّل_كوماند` | `scripts.deploy_simple.run_command` | دالة |
| `سكريبتس_ديبلوي_سيمبل_كلين_بويلد_ارتيفاكتس` | `scripts.deploy_simple.clean_build_artifacts` | دالة |
| `سكريبتس_ديبلوي_سيمبل_مين` | `scripts.deploy_simple.main` | دالة |
| `سكريبتس_ديبلوي_سيمبل_وبلود_إلى_بيبي` | `scripts.deploy_simple.upload_to_pypi` | دالة |
| `سكريبتس_سيتوب_ديف_ينف_تشيك_بيثون_فيرسيون` | `scripts.setup_dev_env.check_python_version` | دالة |
| `سكريبتس_سيتوب_ديف_ينف_سيتوب_بر_كوميت` | `scripts.setup_dev_env.setup_pre_commit` | دالة |
| `سكريبتس_سيتوب_ديف_ينف_شغّل_تيستس` | `scripts.setup_dev_env.run_tests` | دالة |
| `سكريبتس_سيتوب_ديف_ينف_شغّل_كوماند` | `scripts.setup_dev_env.run_command` | دالة |
| `سكريبتس_سيتوب_ديف_ينف_فيريفي_ينستالاتيون` | `scripts.setup_dev_env.verify_installation` | دالة |
| `سكريبتس_سيتوب_ديف_ينف_مين` | `scripts.setup_dev_env.main` | دالة |
| `سكريبتس_سيتوب_ديف_ينف_ينستال_ديبيندينسيس` | `scripts.setup_dev_env.install_dependencies` | دالة |
