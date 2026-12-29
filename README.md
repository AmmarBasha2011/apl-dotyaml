Last updated: 2026-12-08

# مكتبة dotyaml للغة APL

مكتبة dotyaml للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `dotyaml`.

## التثبيت

```
عمار مكتبة تحميل dotyaml
```

أو من داخل مشروعك:

```apl
استورد dotyaml
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `dotyaml`، فلازم تكون متسطبة:

```
pip install dotyaml
```

## الكلمات اللي بتضيفها

**15 عنصراً عربياً** (الدوال: 14، الثوابت: 1).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `دوتيامل_ترانسفورمير_سطّح_قاموس` | `dotyaml.transformer.flatten_dict` | دالة |
| `دوتيامل_ترانسفورمير_كونفيرت_قيمة_إلى_نص` | `dotyaml.transformer.convert_value_to_string` | دالة |
| `دوتيامل_ترانسفورمير_كونفيرت_نص_إلى_قيمة` | `dotyaml.transformer.convert_string_to_value` | دالة |
| `دوتيامل_ترانسفورمير_ونفلاتين_ينف_فارس` | `dotyaml.transformer.unflatten_env_vars` | دالة |
| `دوتيامل_لودير_إعداد_لودير` | `dotyaml.loader.ConfigLoader` | دالة |
| `دوتيامل_لودير_إعداد_لودير_حمّل_عرض` | `dotyaml.loader.ConfigLoader.load_view` | دالة |
| `دوتيامل_لودير_إعداد_لودير_حمّل_فروم_يامل` | `dotyaml.loader.ConfigLoader.load_from_yaml` | دالة |
| `دوتيامل_لودير_إعداد_لودير_حمّل_فروم_ينف` | `dotyaml.loader.ConfigLoader.load_from_env` | دالة |
| `دوتيامل_لودير_إعداد_لودير_ضبط_ينف_فارس` | `dotyaml.loader.ConfigLoader.set_env_vars` | دالة |
| `دوتيامل_لودير_حمّل_إعداد` | `dotyaml.loader.load_config` | دالة |
| `دوتيامل_لودير_حمّل_يامل` | `dotyaml.loader.load_yaml` | دالة |
| `دوتيامل_لودير_حمّل_يامل_عرض` | `dotyaml.loader.load_yaml_view` | دالة |
| `دوتيامل_لودير_ديب_ميرج_ديكتس` | `dotyaml.loader.deep_merge_dicts` | دالة |
| `دوتيامل_ينتيربولاتيون_ينتيربولات_ينف_فارس` | `dotyaml.interpolation.interpolate_env_vars` | دالة |
| `دوتيامل_لودير_دوتينف_افيلابل` | `dotyaml.loader.DOTENV_AVAILABLE` | ثابت |
