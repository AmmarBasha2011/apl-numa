Last updated: 2026-12-18

# مكتبة numa للغة APL

مكتبة numa للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `numa`.

## التثبيت

```
عمار مكتبة تحميل numa
```

أو من داخل مشروعك:

```apl
استورد numa
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `numa`، فلازم تكون متسطبة:

```
pip install py-libnuma
```

## الكلمات اللي بتضيفها

**37 عنصراً عربياً** (الدوال: 32، الثوابت: 5).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `نوما_بيتماسك_ت` | `numa.bitmask_t` | دالة |
| `نوما_راوندوب` | `numa.roundup` | دالة |
| `نوما_ستشيدول_بيند` | `numa.schedule.bind` | دالة |
| `نوما_ستشيدول_جلب_افينيتيف_كبوس` | `numa.schedule.get_affinitive_cpus` | دالة |
| `نوما_ستشيدول_جلب_افينيتيف_نوديس` | `numa.schedule.get_affinitive_nodes` | دالة |
| `نوما_ستشيدول_جلب_الويد_كبوس_نوم` | `numa.schedule.get_allowed_cpus_num` | دالة |
| `نوما_ستشيدول_جلب_الويد_نوديس_نوم` | `numa.schedule.get_allowed_nodes_num` | دالة |
| `نوما_ستشيدول_جلب_بريفيريد_نود` | `numa.schedule.get_preferred_node` | دالة |
| `نوما_ستشيدول_شغّل_عند_كبوس` | `numa.schedule.run_on_cpus` | دالة |
| `نوما_ستشيدول_شغّل_عند_كل_كبوس` | `numa.schedule.run_on_all_cpus` | دالة |
| `نوما_ستشيدول_شغّل_عند_كل_نوديس` | `numa.schedule.run_on_all_nodes` | دالة |
| `نوما_ستشيدول_شغّل_عند_نوديس` | `numa.schedule.run_on_nodes` | دالة |
| `نوما_ستشيدول_ضبط_بريفيريد_نود` | `numa.schedule.set_preferred_node` | دالة |
| `نوما_كبو_ضبط_ت` | `numa.cpu_set_t` | دالة |
| `نوما_معلومات_جلب_أقصى_بوسيبل_نود` | `numa.info.get_max_possible_node` | دالة |
| `نوما_معلومات_جلب_أقصى_نود` | `numa.info.get_max_node` | دالة |
| `نوما_معلومات_جلب_نوم_كونفيجوريد_كبوس` | `numa.info.get_num_configured_cpus` | دالة |
| `نوما_معلومات_جلب_نوم_كونفيجوريد_نوديس` | `numa.info.get_num_configured_nodes` | دالة |
| `نوما_معلومات_كبو_إلى_نود` | `numa.info.cpu_to_node` | دالة |
| `نوما_معلومات_نود_إلى_كبوس` | `numa.info.node_to_cpus` | دالة |
| `نوما_معلومات_نوما_افيلابل` | `numa.info.numa_available` | دالة |
| `نوما_معلومات_نوما_ديستانك` | `numa.info.numa_distance` | دالة |
| `نوما_معلومات_نوما_هاردوار_معلومات` | `numa.info.numa_hardware_info` | دالة |
| `نوما_ميموري_جلب_الوكاتيون_الويد_نوديس` | `numa.memory.get_allocation_allowed_nodes` | دالة |
| `نوما_ميموري_جلب_تشابك_نوديس` | `numa.memory.get_interleave_nodes` | دالة |
| `نوما_ميموري_جلب_ميمبيند_نوديس` | `numa.memory.get_membind_nodes` | دالة |
| `نوما_ميموري_ضبط_تشابك_نوديس` | `numa.memory.set_interleave_nodes` | دالة |
| `نوما_ميموري_ضبط_لوكال_الوك` | `numa.memory.set_local_alloc` | دالة |
| `نوما_ميموري_ضبط_ميمبيند_نوديس` | `numa.memory.set_membind_nodes` | دالة |
| `نوما_ميموري_نود_ميموري_معلومات` | `numa.memory.node_memory_info` | دالة |
| `نوما_نوديماسك_ت` | `numa.nodemask_t` | دالة |
| `نوما_وتيلس_جلب_بيتسيت_قائمة` | `numa.utils.get_bitset_list` | دالة |
| `نوما_MAX_نومانوديس` | `numa.MAX_NUMANODES` | ثابت |
| `نوما_NR_CPUS` | `numa.NR_CPUS` | ثابت |
| `نوما_RTLD_LOCAL` | `numa.RTLD_LOCAL` | ثابت |
| `نوما_RTLD_جلوبال` | `numa.RTLD_GLOBAL` | ثابت |
| `نوما_افتراضي_MODE` | `numa.DEFAULT_MODE` | ثابت |
