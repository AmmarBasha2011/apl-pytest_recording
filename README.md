Last updated: 2026-12-07

# مكتبة pytest_recording للغة APL

مكتبة pytest_recording للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `pytest_recording`.

## التثبيت

```
عمار مكتبة تحميل pytest_recording
```

أو من داخل مشروعك:

```apl
استورد pytest_recording
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `pytest_recording`، فلازم تكون متسطبة:

```
pip install pytest-recording
```

## الكلمات اللي بتضيفها

**28 عنصراً عربياً** (الدوال: 26، الثوابت: 2).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بيتيست_ريكوردينج_بلوجين_بيتيست_ادهوكس` | `pytest_recording.plugin.pytest_addhooks` | دالة |
| `بيتيست_ريكوردينج_بلوجين_بيتيست_ادوبتيون` | `pytest_recording.plugin.pytest_addoption` | دالة |
| `بيتيست_ريكوردينج_بلوجين_بيتيست_كونفيجور` | `pytest_recording.plugin.pytest_configure` | دالة |
| `بيتيست_ريكوردينج_بلوجين_بيتيست_ونكونفيجور` | `pytest_recording.plugin.pytest_unconfigure` | دالة |
| `بيتيست_ريكوردينج_بلوجين_جلب_افتراضي_كاسيت_اسم` | `pytest_recording.plugin.get_default_cassette_name` | دالة |
| `بيتيست_ريكوردينج_فاليداتيون_فاليدات_بلوك_نيتورك_مارك` | `pytest_recording.validation.validate_block_network_mark` | دالة |
| `بيتيست_ريكوردينج_نيتورك_إلى_نص` | `pytest_recording.network.to_string` | دالة |
| `بيتيست_ريكوردينج_نيتورك_بلوك` | `pytest_recording.network.block` | دالة |
| `بيتيست_ريكوردينج_نيتورك_بلوك_بيكورل` | `pytest_recording.network.block_pycurl` | دالة |
| `بيتيست_ريكوردينج_نيتورك_بلوك_سوكيت` | `pytest_recording.network.block_socket` | دالة |
| `بيتيست_ريكوردينج_نيتورك_بلوكينج_كونتيكست` | `pytest_recording.network.blocking_context` | دالة |
| `بيتيست_ريكوردينج_نيتورك_بي_كورل_غلاف` | `pytest_recording.network.PyCurlWrapper` | دالة |
| `بيتيست_ريكوردينج_نيتورك_تشيك_بيكورل_ينستاليد` | `pytest_recording.network.check_pycurl_installed` | دالة |
| `بيتيست_ريكوردينج_نيتورك_ماك_سوكيتبير_جوارد` | `pytest_recording.network.make_socketpair_guard` | دالة |
| `بيتيست_ريكوردينج_نيتورك_ماك_نيتورك_جوارد` | `pytest_recording.network.make_network_guard` | دالة |
| `بيتيست_ريكوردينج_نيتورك_نيتورك_ديسابليد_خطأ` | `pytest_recording.network.network_disabled_error` | دالة |
| `بيتيست_ريكوردينج_نيتورك_هل_بريفات_يب` | `pytest_recording.network.is_private_ip` | دالة |
| `بيتيست_ريكوردينج_نيتورك_هل_هوست_الويد` | `pytest_recording.network.is_host_allowed` | دالة |
| `بيتيست_ريكوردينج_نيتورك_هل_هوست_ين_الويد_هوستس` | `pytest_recording.network.is_host_in_allowed_hosts` | دالة |
| `بيتيست_ريكوردينج_نيتورك_ونبلوك` | `pytest_recording.network.unblock` | دالة |
| `بيتيست_ريكوردينج_نيتورك_ونبلوك_بيكورل` | `pytest_recording.network.unblock_pycurl` | دالة |
| `بيتيست_ريكوردينج_نيتورك_ونبلوك_سوكيت` | `pytest_recording.network.unblock_socket` | دالة |
| `بيتيست_ريكوردينج_هوكس_بيتيست_ريكوردينج_كونفيجور` | `pytest_recording.hooks.pytest_recording_configure` | دالة |
| `بيتيست_ريكوردينج_وتيلس_فريد` | `pytest_recording.utils.unique` | دالة |
| `بيتيست_ريكوردينج_وتيلس_ميرج_كوارجس` | `pytest_recording.utils.merge_kwargs` | دالة |
| `بيتيست_ريكوردينج_وتيلس_ونباك` | `pytest_recording.utils.unpack` | دالة |
| `بيتيست_ريكوردينج_بلوجين_TYPE_تشيكينج` | `pytest_recording.plugin.TYPE_CHECKING` | ثابت |
| `بيتيست_ريكوردينج_هوكس_TYPE_تشيكينج` | `pytest_recording.hooks.TYPE_CHECKING` | ثابت |
