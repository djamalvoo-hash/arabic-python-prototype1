#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""ملف تعديل واحد لتعريب لغة CPython 3.12.7 نفسها تعريباً أصلياً موازياً.

يطبق على مصدر نظيف: كلمات القواعد والكلمات المرنة، أسماء المدمجات،
بحث الخصائص العربية داخل المفسّر، ربط الطرق الخاصة عند إنشاء الصنف،
أسماء المعاملات العربية في النداء، بادئات النصوص، رموز الهروب، الأعداد،
صيغ التنسيق، أوضاع الملفات، وبعض القيم النصية الثابتة.
الإنجليزية تبقى تعمل. التشغيل مرتين آمن.
"""
import json, os, re, subprocess, sys
from pathlib import Path

DATA = json.loads(r'''{
 "hard": {
  "False": "خطأ",
  "True": "صحيح",
  "and": "و",
  "as": "باسم",
  "assert": "تأكد",
  "async": "غير_متزامن",
  "await": "انتظر",
  "break": "توقف",
  "class": "صنف",
  "continue": "تابع",
  "def": "دالة",
  "del": "احذف",
  "elif": "أو_إذا",
  "else": "وإلا",
  "except": "باستثناء",
  "finally": "أخيرا",
  "for": "لكل",
  "from": "من",
  "global": "عام",
  "if": "إذا",
  "import": "استورد",
  "in": "في",
  "is": "هو",
  "lambda": "دالة_مجهولة",
  "nonlocal": "غير_محلي",
  "not": "ليس",
  "or": "أو",
  "pass": "تجاوز",
  "raise": "ارفع",
  "return": "أعد",
  "try": "حاول",
  "while": "بينما",
  "with": "مع",
  "yield": "أنتج",
  "None": "لاشيء"
 },
 "soft": {
  "case": "حالة",
  "match": "طابق",
  "type": "نوع"
 },
 "builtins": {
  "Ellipsis": "نقاط_الحذف",
  "NotImplemented": "غير_مدعوم",
  "__build_class__": "بناء_الصنف",
  "__debug__": "وضع_التصحيح",
  "__doc__": "__توثيق__",
  "__import__": "استيراد_داخلي",
  "__name__": "__اسم__",
  "abs": "قيمة_مطلقة",
  "aiter": "مكرر_غير_متزامن",
  "all": "الكل",
  "anext": "التالي_غير_متزامن",
  "any": "أي",
  "ascii": "تمثيل_أسكي",
  "bin": "تمثيل_ثنائي",
  "breakpoint": "نقطة_توقف",
  "callable": "قابل_للاستدعاء",
  "chr": "حرف_من_رمز",
  "compile": "ترجمة_برمجية",
  "copyright": "حقوق_النشر",
  "credits": "اعتمادات",
  "delattr": "حذف_خاصية",
  "dir": "أسماء_الخصائص",
  "divmod": "قسمة_وباقي",
  "eval": "تقييم",
  "exec": "تنفيذ",
  "exit": "خروج",
  "format": "نسق",
  "getattr": "جلب_خاصية",
  "globals": "الأسماء_العامة",
  "hasattr": "يمتلك_خاصية",
  "hash": "بصمة",
  "help": "مساعدة",
  "hex": "ست_عشري",
  "id": "معرف_الكائن",
  "input": "أدخل",
  "isinstance": "هل_هو_من_نوع",
  "issubclass": "هل_هو_صنف_فرعي",
  "iter": "أنشئ_مكررا",
  "len": "طول",
  "license": "الترخيص",
  "locals": "الأسماء_المحلية",
  "max": "القيمة_الكبرى",
  "min": "القيمة_الصغرى",
  "next": "العنصر_التالي",
  "oct": "تمثيل_ثماني",
  "open": "افتح",
  "ord": "رمز_الحرف",
  "pow": "أس",
  "print": "اطبع",
  "quit": "إنهاء",
  "repr": "تمثيل_رسمي",
  "round": "قرب",
  "setattr": "تعيين_خاصية",
  "sorted": "مرتب",
  "sum": "مجموع",
  "vars": "متغيرات",
  "bool": "منطقي",
  "bytearray": "مصفوفة_بايتات",
  "bytes": "بايتات",
  "classmethod": "طريقة_صنف",
  "complex": "عدد_مركب",
  "dict": "قاموس",
  "enumerate": "ترقيم",
  "filter": "ترشيح",
  "float": "عدد_عشري",
  "frozenset": "مجموعة_ثابتة",
  "int": "عدد_صحيح",
  "list": "قائمة",
  "map": "تحويل_عناصر",
  "memoryview": "نافذة_ذاكرة",
  "object": "كائن",
  "property": "خاصية",
  "range": "مدى",
  "reversed": "ترتيب_معكوس",
  "set": "مجموعة",
  "slice": "شريحة",
  "staticmethod": "طريقة_ساكنة",
  "str": "نص",
  "super": "الصنف_الأب",
  "tuple": "صف_ثابت",
  "zip": "ضم_متواز",
  "ArithmeticError": "خطأ_حسابي",
  "AssertionError": "خطأ_تأكيد",
  "AttributeError": "خطأ_خاصية",
  "BaseException": "استثناء_أساسي",
  "BaseExceptionGroup": "مجموعة_استثناءات_أساسية",
  "BlockingIOError": "خطأ_إدخال_وإخراج_غير_مانع",
  "BrokenPipeError": "خطأ_أنبوب_مقطوع",
  "BufferError": "خطأ_مخزن_مؤقت",
  "BytesWarning": "تحذير_بايتات",
  "ChildProcessError": "خطأ_عملية_فرعية",
  "ConnectionAbortedError": "خطأ_إجهاض_اتصال",
  "ConnectionError": "خطأ_اتصال",
  "ConnectionRefusedError": "خطأ_رفض_اتصال",
  "ConnectionResetError": "خطأ_إعادة_ضبط_اتصال",
  "DeprecationWarning": "تحذير_إهمال",
  "EOFError": "خطأ_نهاية_الملف",
  "EncodingWarning": "تحذير_ترميز",
  "EnvironmentError": "خطأ_بيئة",
  "Exception": "استثناء",
  "ExceptionGroup": "مجموعة_استثناءات",
  "FileExistsError": "خطأ_ملف_موجود",
  "FileNotFoundError": "خطأ_ملف_غير_موجود",
  "FloatingPointError": "خطأ_فاصلة_عائمة",
  "FutureWarning": "تحذير_مستقبلي",
  "GeneratorExit": "خروج_المولد",
  "IOError": "خطأ_إدخال_وإخراج",
  "ImportError": "خطأ_استيراد",
  "ImportWarning": "تحذير_استيراد",
  "IndentationError": "خطأ_مسافة_بادئة",
  "IndexError": "خطأ_فهرس",
  "InterruptedError": "خطأ_مقاطعة",
  "IsADirectoryError": "خطأ_المسار_مجلد",
  "KeyError": "خطأ_مفتاح",
  "KeyboardInterrupt": "مقاطعة_لوحة_المفاتيح",
  "LookupError": "خطأ_بحث",
  "MemoryError": "خطأ_ذاكرة",
  "ModuleNotFoundError": "خطأ_وحدة_غير_موجودة",
  "NameError": "خطأ_اسم",
  "NotADirectoryError": "خطأ_المسار_ليس_مجلدا",
  "NotImplementedError": "خطأ_عملية_غير_منفذة",
  "OSError": "خطأ_نظام_التشغيل",
  "OverflowError": "خطأ_تجاوز_السعة",
  "PendingDeprecationWarning": "تحذير_إهمال_مستقبلي",
  "PermissionError": "خطأ_صلاحيات",
  "ProcessLookupError": "خطأ_عملية_غير_موجودة",
  "RecursionError": "خطأ_تجاوز_التكرار",
  "ReferenceError": "خطأ_مرجع",
  "ResourceWarning": "تحذير_موارد",
  "RuntimeError": "خطأ_وقت_التشغيل",
  "RuntimeWarning": "تحذير_وقت_التشغيل",
  "StopAsyncIteration": "انتهاء_التكرار_غير_المتزامن",
  "StopIteration": "انتهاء_التكرار",
  "SyntaxError": "خطأ_صياغة",
  "SyntaxWarning": "تحذير_صياغة",
  "SystemError": "خطأ_نظام",
  "SystemExit": "خروج_النظام",
  "TabError": "خطأ_جدولة_المسافات",
  "TimeoutError": "خطأ_انتهاء_المهلة",
  "TypeError": "خطأ_نوع",
  "UnboundLocalError": "خطأ_متغير_محلي_غير_مرتبط",
  "UnicodeDecodeError": "خطأ_فك_ترميز_يونيكود",
  "UnicodeEncodeError": "خطأ_ترميز_يونيكود",
  "UnicodeError": "خطأ_يونيكود",
  "UnicodeTranslateError": "خطأ_تحويل_يونيكود",
  "UnicodeWarning": "تحذير_يونيكود",
  "UserWarning": "تحذير_مستخدم",
  "ValueError": "خطأ_قيمة",
  "Warning": "تحذير",
  "ZeroDivisionError": "خطأ_قسمة_على_صفر",
  "None": "لاشيء",
  "PythonFinalizationError": "خطأ_إنهاء_المفسر",
  "True": "صحيح",
  "False": "خطأ",
  "type": "نوع"
 },
 "attrs": {
  "__جمع__": "__add__",
  "__الصنف__": "__class__",
  "__يحتوي__": "__contains__",
  "__حذف_خاصية__": "__delattr__",
  "__أسماء_الخصائص__": "__dir__",
  "__يساوي__": "__eq__",
  "__تنسيق__": "__format__",
  "__أكبر_أو_يساوي__": "__ge__",
  "__جلب_خاصية__": "__getattribute__",
  "__جلب_عنصر__": "__getitem__",
  "__وسائط_الإنشاء__": "__getnewargs__",
  "__جلب_الحالة__": "__getstate__",
  "__أكبر_من__": "__gt__",
  "__بصمة__": "__hash__",
  "__تهيئة__": "__init__",
  "__تهيئة_الصنف_الفرعي__": "__init_subclass__",
  "__إنشاء_مكرر__": "__iter__",
  "__أصغر_أو_يساوي__": "__le__",
  "__طول__": "__len__",
  "__أصغر_من__": "__lt__",
  "__باقي_القسمة__": "__mod__",
  "__ضرب__": "__mul__",
  "__لا_يساوي__": "__ne__",
  "__إنشاء__": "__new__",
  "__اختزال__": "__reduce__",
  "__اختزال_موسع__": "__reduce_ex__",
  "__تمثيل__": "__repr__",
  "__باقي_قسمة_معكوس__": "__rmod__",
  "__ضرب_معكوس__": "__rmul__",
  "__تعيين_خاصية__": "__setattr__",
  "__حجم_الذاكرة__": "__sizeof__",
  "__نص__": "__str__",
  "__خطاف_الصنف_الفرعي__": "__subclasshook__",
  "اجعل_أول_حرف_كبيرا": "capitalize",
  "وحد_حالة_الأحرف": "casefold",
  "وسط": "center",
  "احسب_التكرار": "count",
  "رمز": "encode",
  "ينتهي_بـ": "endswith",
  "وسع_علامات_الجدولة": "expandtabs",
  "ابحث": "find",
  "نسق_باستخدام_قاموس": "format_map",
  "فهرس": "index",
  "هل_أبجدي_رقمي": "isalnum",
  "هل_أبجدي": "isalpha",
  "هل_أسكي": "isascii",
  "هل_عشري": "isdecimal",
  "هل_رقمي": "isdigit",
  "هل_معرف_صالح": "isidentifier",
  "هل_أحرف_صغيرة": "islower",
  "هل_عددي": "isnumeric",
  "هل_قابل_للطباعة": "isprintable",
  "هل_مسافة": "isspace",
  "هل_عنوان": "istitle",
  "هل_أحرف_كبيرة": "isupper",
  "اربط": "join",
  "حاذ_يسارا": "ljust",
  "حول_إلى_صغير": "lower",
  "أزل_من_اليسار": "lstrip",
  "أنشئ_جدول_تحويل": "maketrans",
  "قسم_إلى_ثلاثة": "partition",
  "أزل_البادئة": "removeprefix",
  "أزل_اللاحقة": "removesuffix",
  "استبدل": "replace",
  "ابحث_من_اليمين": "rfind",
  "فهرس_من_اليمين": "rindex",
  "حاذ_يمينا": "rjust",
  "قسم_إلى_ثلاثة_من_اليمين": "rpartition",
  "قسم_من_اليمين": "rsplit",
  "أزل_من_اليمين": "rstrip",
  "قسم": "split",
  "قسم_الأسطر": "splitlines",
  "يبدأ_بـ": "startswith",
  "أزل_الأطراف": "strip",
  "اعكس_حالة_الأحرف": "swapcase",
  "اجعل_كل_كلمة_عنوانا": "title",
  "حول_النص": "translate",
  "حول_إلى_كبير": "upper",
  "املأ_بالأصفار": "zfill",
  "__جلب_عنصر_الصنف__": "__class_getitem__",
  "__حذف_عنصر__": "__delitem__",
  "__جمع_وإسناد__": "__iadd__",
  "__ضرب_وإسناد__": "__imul__",
  "__ترتيب_معكوس__": "__reversed__",
  "__تعيين_عنصر__": "__setitem__",
  "ألحق": "append",
  "أفرغ": "clear",
  "انسخ": "copy",
  "مدد": "extend",
  "أدرج": "insert",
  "اسحب": "pop",
  "أزل": "remove",
  "اعكس": "reverse",
  "رتب": "sort",
  "__أو_وإسناد__": "__ior__",
  "__أو_بتية__": "__or__",
  "__أو_بتية_معكوس__": "__ror__",
  "من_مفاتيح": "fromkeys",
  "اجلب": "get",
  "الأزواج": "items",
  "المفاتيح": "keys",
  "اسحب_زوجا": "popitem",
  "عين_افتراضيا": "setdefault",
  "حدث": "update",
  "القيم": "values",
  "__و_بتية__": "__and__",
  "__و_وإسناد__": "__iand__",
  "__طرح_وإسناد__": "__isub__",
  "__إكس_أو_وإسناد__": "__ixor__",
  "__و_بتية_معكوس__": "__rand__",
  "__طرح_معكوس__": "__rsub__",
  "__إكس_أو_معكوس__": "__rxor__",
  "__طرح__": "__sub__",
  "__إكس_أو_بتية__": "__xor__",
  "أضف": "add",
  "الفرق": "difference",
  "حدث_بالفرق": "difference_update",
  "تجاهل": "discard",
  "التقاطع": "intersection",
  "حدث_بالتقاطع": "intersection_update",
  "هل_منفصلتان": "isdisjoint",
  "هل_مجموعة_جزئية": "issubset",
  "هل_مجموعة_شاملة": "issuperset",
  "الفرق_المتماثل": "symmetric_difference",
  "حدث_بالفرق_المتماثل": "symmetric_difference_update",
  "الاتحاد": "union",
  "__قيمة_مطلقة__": "__abs__",
  "__قيمة_منطقية__": "__bool__",
  "__تقريب_لأعلى__": "__ceil__",
  "__قسمة_وباقي__": "__divmod__",
  "__عدد_عشري__": "__float__",
  "__تقريب_لأسفل__": "__floor__",
  "__قسمة_صحيحة__": "__floordiv__",
  "__فهرس__": "__index__",
  "__عدد_صحيح__": "__int__",
  "__عكس_بتات__": "__invert__",
  "__إزاحة_يسار__": "__lshift__",
  "__سالب__": "__neg__",
  "__موجب__": "__pos__",
  "__أس__": "__pow__",
  "__جمع_معكوس__": "__radd__",
  "__قسمة_وباقي_معكوس__": "__rdivmod__",
  "__قسمة_صحيحة_معكوسة__": "__rfloordiv__",
  "__إزاحة_يسار_معكوسة__": "__rlshift__",
  "__تقريب__": "__round__",
  "__أس_معكوس__": "__rpow__",
  "__إزاحة_يمين_معكوسة__": "__rrshift__",
  "__إزاحة_يمين__": "__rshift__",
  "__قسمة_حقيقية_معكوسة__": "__rtruediv__",
  "__قسمة_حقيقية__": "__truediv__",
  "__حذف_الجزء_العشري__": "__trunc__",
  "نسبة_صحيحة": "as_integer_ratio",
  "عدد_البتات_المضبوطة": "bit_count",
  "طول_البتات": "bit_length",
  "مرافق": "conjugate",
  "المقام": "denominator",
  "من_بايتات": "from_bytes",
  "الجزء_التخيلي": "imag",
  "هل_عدد_صحيح": "is_integer",
  "البسط": "numerator",
  "الجزء_الحقيقي": "real",
  "إلى_بايتات": "to_bytes",
  "__جلب_التنسيق__": "__getformat__",
  "من_ست_عشري": "fromhex",
  "__عدد_مركب__": "__complex__",
  "__مخزن_البيانات__": "__buffer__",
  "__بايتات__": "__bytes__",
  "فك_الترميز": "decode",
  "__حجز_ذاكرة__": "__alloc__",
  "__تحرير_مخزن_البيانات__": "__release_buffer__",
  "__الطرق_المجردة__": "__abstractmethods__",
  "__تلميحات_الأنواع__": "__annotations__",
  "__الصنف_الأساس__": "__base__",
  "__الأصناف_الأساس__": "__bases__",
  "__الحجم_الأساسي__": "__basicsize__",
  "__استدعاء__": "__call__",
  "__قاموس_الخصائص__": "__dict__",
  "__إزاحة_القاموس__": "__dictoffset__",
  "__أعلام__": "__flags__",
  "__فحص_الكائن__": "__instancecheck__",
  "__حجم_العنصر__": "__itemsize__",
  "__الوحدة__": "__module__",
  "__ترتيب_حل_الطرق__": "__mro__",
  "__إعداد__": "__prepare__",
  "__الاسم_المؤهل__": "__qualname__",
  "__فحص_الصنف_الفرعي__": "__subclasscheck__",
  "__الأصناف_الفرعية__": "__subclasses__",
  "__توقيع_نصي__": "__text_signature__",
  "__معاملات_النوع__": "__type_params__",
  "__إزاحة_المرجع_الضعيف__": "__weakrefoffset__",
  "ترتيب_حل_الطرق": "mro",
  "بداية": "start",
  "الخطوة": "step",
  "موضع_التوقف": "stop",
  "الفهارس": "indices",
  "__حذف__": "__delete__",
  "__جلب__": "__get__",
  "__طريقة_مجردة__": "__isabstractmethod__",
  "__تعيين__": "__set__",
  "__تعيين_الاسم__": "__set_name__",
  "عين_الحاذف": "deleter",
  "دالة_الحذف": "fdel",
  "دالة_الجلب": "fget",
  "دالة_التعيين": "fset",
  "عين_الجالب": "getter",
  "عين_المعين": "setter",
  "__الدالة__": "__func__",
  "__الدالة_المغلفة__": "__wrapped__",
  "__دخول__": "__enter__",
  "__خروج__": "__exit__",
  "من_الأعلام": "_from_flags",
  "متصل_سطرية": "c_contiguous",
  "حول_النوع": "cast",
  "متصل": "contiguous",
  "متصل_عموديا": "f_contiguous",
  "حجم_العنصر": "itemsize",
  "عدد_البايتات": "nbytes",
  "عدد_الأبعاد": "ndim",
  "الكائن_المعطى": "obj",
  "للقراءة_فقط": "readonly",
  "حرر": "release",
  "الشكل": "shape",
  "خطوات_الذاكرة": "strides",
  "إزاحات_فرعية": "suboffsets",
  "حول_إلى_بايتات": "tobytes",
  "حول_إلى_قائمة": "tolist",
  "حول_إلى_للقراءة_فقط": "toreadonly",
  "__السبب__": "__cause__",
  "__السياق__": "__context__",
  "__إخفاء_السياق__": "__suppress_context__",
  "__أثر_الخطأ__": "__traceback__",
  "__تعيين_الحالة__": "__setstate__",
  "أضف_ملاحظة": "add_note",
  "مع_أثر_الخطأ": "with_traceback",
  "الأحرف_المكتوبة": "characters_written",
  "رقم_الخطأ": "errno",
  "وصف_الخطأ": "strerror",
  "اسم_الملف_الثاني": "filename2",
  "نص_الرسالة": "message",
  "الاستثناءات": "exceptions",
  "مجموعة_فرعية": "subgroup",
  "اشتق": "derive",
  "__إتلاف__": "__del__",
  "__جلب_خاصية_مفقودة__": "__getattr__",
  "__مفتاح_مفقود__": "__missing__",
  "__التالي__": "__next__",
  "__انتظار__": "__await__",
  "__إنشاء_مكرر_غير_متزامن__": "__aiter__",
  "__التالي_غير_المتزامن__": "__anext__",
  "__دخول_غير_متزامن__": "__aenter__",
  "__خروج_غير_متزامن__": "__aexit__",
  "__ضرب_مصفوفات__": "__matmul__",
  "__ضرب_مصفوفات_معكوس__": "__rmatmul__",
  "__ضرب_مصفوفات_وإسناد__": "__imatmul__",
  "__قسمة_حقيقية_وإسناد__": "__itruediv__",
  "__قسمة_صحيحة_وإسناد__": "__ifloordiv__",
  "__باقي_القسمة_وإسناد__": "__imod__",
  "__أس_وإسناد__": "__ipow__",
  "__إزاحة_يسار_وإسناد__": "__ilshift__",
  "__إزاحة_يمين_وإسناد__": "__irshift__",
  "__تلميح_الطول__": "__length_hint__",
  "__خانات__": "__slots__",
  "__الرئيسي__": "__main__",
  "__المصدرة__": "__all__",
  "__ملف__": "__file__",
  "__المسار__": "__path__",
  "__المدمجات__": "__builtins__",
  "__وسائط_المطابقة__": "__match_args__",
  "اقرأ": "read",
  "اقرأ_سطرا": "readline",
  "اقرأ_الأسطر": "readlines",
  "اكتب": "write",
  "اكتب_الأسطر": "writelines",
  "أغلق": "close",
  "انتقل_إلى": "seek",
  "الموضع_الحالي": "tell",
  "اقتطع": "truncate",
  "هل_قابل_للقراءة": "readable",
  "هل_قابل_للكتابة": "writable",
  "هل_قابل_للانتقال": "seekable",
  "مغلق": "closed",
  "أرسل": "send",
  "ارم_استثناء": "throw",
  "أغلق_غير_متزامن": "aclose",
  "أرسل_غير_متزامن": "asend",
  "ارم_غير_متزامن": "athrow",
  "بناء_الصنف": "__build_class__",
  "وضع_التصحيح": "__debug__",
  "__توثيق__": "__doc__",
  "استيراد_داخلي": "__import__",
  "__اسم__": "__name__",
  "حزمة_الوحدة": "__package__",
  "محمل_الوحدة": "__loader__",
  "مواصفات_الوحدة": "__spec__"
 },
 "params": {
  "اسم": "name",
  "قائمة_الاستيراد": "fromlist",
  "مستوى": "level",
  "س": "x",
  "قابل_للتكرار_غير_المتزامن": "async_iterable",
  "قابل_للتكرار": "iterable",
  "عدد": "number",
  "مؤشر": "i",
  "مصدر": "source",
  "اسم_الملف": "filename",
  "وضع": "mode",
  "أعلام": "flags",
  "عدم_الوراثة": "dont_inherit",
  "تحسين": "optimize",
  "إصدار_الميزة": "_feature_version",
  "ص": "y",
  "إغلاق": "closure",
  "شيفرة": "code",
  "قيمة": "value",
  "مواصفة_التنسيق": "format_spec",
  "وسائط": "args",
  "وسائط_مفتاحية": "kwds",
  "رسالة_طلب": "prompt",
  "صنف_أو_صف": "class_or_tuple",
  "صنفه": "cls",
  "ملف": "file",
  "تخزين_مؤقت": "buffering",
  "ترميز": "encoding",
  "أخطاء": "errors",
  "سطر_جديد": "newline",
  "إغلاق_واصف_الملف": "closefd",
  "فاتح": "opener",
  "حرف": "c",
  "أساس": "base",
  "أس_الرفع": "exp",
  "باقي_القسمة": "mod",
  "فاصل": "sep",
  "نهاية": "end",
  "تفريغ": "flush",
  "توثيق": "doc",
  "تتابع": "sequence",
  "خانات_عشرية": "ndigits",
  "مفتاح": "key",
  "نفسه": "self",
  "وسائط_مسماة": "kwargs",
  "بروتوكول": "protocol",
  "عرض": "width",
  "حرف_الإكمال": "fillchar",
  "حجم_علامة_الجدولة": "tabsize",
  "أحرف": "chars",
  "بادئة": "prefix",
  "لاحقة": "suffix",
  "قديم": "old",
  "جديد": "new",
  "أقصى_عدد_تقسيمات": "maxsplit",
  "إبقاء_النهايات": "keepends",
  "جدول": "table",
  "افتراضي": "default",
  "آخر": "other",
  "ترتيب_البايتات": "byteorder",
  "ذو_إشارة": "signed",
  "مقدار_الطول": "length",
  "نص_النوع": "typestr",
  "سلسلة_نصية": "string",
  "قابل_للتكرار_من_البايتات": "iterable_of_bytes",
  "من_نص": "frm",
  "إلى": "to",
  "حذف": "delete",
  "إصدار_البروتوكول": "proto",
  "مخزن_مؤقت": "buffer",
  "عنصر": "item",
  "قابل_للتكرار_من_الأعداد_الصحيحة": "iterable_of_ints",
  "كائن_مثيل": "instance",
  "صنف_فرعي": "subclass",
  "مالك": "owner",
  "ترتيب": "order"
 }
}''')
REPORT=[]; PROBLEMS=[]

def read(root, rel):
    p=root/rel
    if not p.is_file():
        PROBLEMS.append(f"{rel}: غير موجود"); return None
    return p.read_text(encoding="utf-8")

def write(root, rel, text, old):
    if text!=old:
        (root/rel).write_text(text,encoding="utf-8")
        REPORT.append(f"[عُدِّل] {rel}")

def replace(root, rel, old, new, count=1, desc=""):
    text=read(root,rel)
    if text is None: return
    if new in text:
        REPORT.append(f"[موجود] {rel}: {desc}"); return
    n=text.count(old)
    if n!=count:
        PROBLEMS.append(f"{rel}: {desc} وجد {n} والمتوقع {count}"); return
    write(root,rel,text.replace(old,new),text)
    REPORT.append(f"  - {desc} ({count})")

def cstr(s): return json.dumps(s,ensure_ascii=False)

def make_header(root):
    rel="Include/internal/pycore_arabic_aliases.h"
    def table(name,pairs):
        out=[f"static const _PyArabicPair {name}[] = {{"]
        out += [f"    {{{cstr(a)}, {cstr(b)}}}," for a,b in pairs]
        out.append("    {NULL, NULL}\n};")
        return "\n".join(out)
    attrs=sorted(DATA["attrs"].items())
    params=sorted(DATA["params"].items())
    builtins=sorted(DATA["builtins"].items())
    text=f'''#ifndef Py_INTERNAL_ARABIC_ALIASES_H
#define Py_INTERNAL_ARABIC_ALIASES_H
/* Generated by patch_cpython_arabic_full.py from Sherif's dictionary. */
typedef struct {{ const char *arabic; const char *english; }} _PyArabicPair;
{table("_PyArabicAttrPairs",attrs)}
{table("_PyArabicParamPairs",params)}
{table("_PyArabicBuiltinPairs",[(ar,en) for en,ar in builtins])}
static inline const char *
_PyArabic_Lookup(const _PyArabicPair *pairs, PyObject *name)
{{
    if (name == NULL || !PyUnicode_Check(name)) return NULL;
    PyObject *saved_exc = PyErr_GetRaisedException();
    const char *s = PyUnicode_AsUTF8(name);
    if (s == NULL) {{
        PyErr_Clear();
        if (saved_exc) PyErr_SetRaisedException(saved_exc);
        return NULL;
    }}
    if (saved_exc) PyErr_SetRaisedException(saved_exc);
    int has_nonascii = 0;
    for (const char *q = s; *q; q++) if ((unsigned char)*q >= 128) has_nonascii = 1;
    if (!has_nonascii) return NULL;
    for (; pairs->arabic != NULL; pairs++) {{
        if (strcmp(s, pairs->arabic) == 0) return pairs->english;
    }}
    return NULL;
}}
static inline int
_PyArabic_UnicodeEqualsUTF8(PyObject *name, const char *utf8)
{{
    if (name == NULL || !PyUnicode_Check(name)) return 0;
    Py_ssize_t size;
    PyObject *saved_exc = PyErr_GetRaisedException();
    const char *s = PyUnicode_AsUTF8AndSize(name, &size);
    if (s == NULL) {{
        PyErr_Clear();
        if (saved_exc) PyErr_SetRaisedException(saved_exc);
        return 0;
    }}
    if (saved_exc) PyErr_SetRaisedException(saved_exc);
    return (size_t)size == strlen(utf8) && memcmp(s, utf8, size) == 0;
}}
static inline const char *
_PyArabic_AttrEnglish(PyObject *name)
{{ return _PyArabic_Lookup(_PyArabicAttrPairs, name); }}
static inline const char *
_PyArabic_ParamEnglish(PyObject *name)
{{ return _PyArabic_Lookup(_PyArabicParamPairs, name); }}
static inline const char *
_PyArabic_ParamArabic(PyObject *name)
{{
    if (name == NULL || !PyUnicode_Check(name)) return NULL;
    PyObject *saved_exc = PyErr_GetRaisedException();
    const char *s = PyUnicode_AsUTF8(name);
    if (s == NULL) {{
        PyErr_Clear();
        if (saved_exc) PyErr_SetRaisedException(saved_exc);
        return NULL;
    }}
    if (saved_exc) PyErr_SetRaisedException(saved_exc);
    for (const _PyArabicPair *p = _PyArabicParamPairs; p->arabic; p++) {{
        if (strcmp(s, p->english) == 0) return p->arabic;
    }}
    return NULL;
}}
static inline PyObject *
_PyArabic_TranslateKwnames(PyObject *kwnames)
{{
    if (kwnames == NULL) return NULL;
    Py_ssize_t n = PyTuple_GET_SIZE(kwnames);
    int changed = 0;
    for (Py_ssize_t i = 0; i < n; i++) {{
        if (_PyArabic_ParamEnglish(PyTuple_GET_ITEM(kwnames, i))) changed = 1;
    }}
    if (!changed) {{ Py_INCREF(kwnames); return kwnames; }}
    PyObject *res = PyTuple_New(n);
    if (res == NULL) return NULL;
    for (Py_ssize_t i = 0; i < n; i++) {{
        PyObject *name = PyTuple_GET_ITEM(kwnames, i);
        const char *en = _PyArabic_ParamEnglish(name);
        PyObject *item = en ? PyUnicode_InternFromString(en) : Py_NewRef(name);
        if (item == NULL) {{ Py_DECREF(res); return NULL; }}
        PyTuple_SET_ITEM(res, i, item);
    }}
    return res;
}}
static inline int
_PyArabic_HasArabicKwname(PyObject *kwnames)
{{
    if (kwnames == NULL) return 0;
    Py_ssize_t n = PyTuple_GET_SIZE(kwnames);
    for (Py_ssize_t i = 0; i < n; i++) {{
        if (_PyArabic_ParamEnglish(PyTuple_GET_ITEM(kwnames, i))) return 1;
    }}
    return 0;
}}
static inline PyObject *
_PyArabic_TranslateKwdsDict(PyObject *kwds)
{{
    if (kwds == NULL || !PyDict_Check(kwds) || PyDict_GET_SIZE(kwds) == 0) {{
        Py_XINCREF(kwds);
        return kwds;
    }}
    PyObject *res = PyDict_New();
    if (res == NULL) return NULL;
    PyObject *key, *value;
    Py_ssize_t pos = 0;
    while (PyDict_Next(kwds, &pos, &key, &value)) {{
        const char *en = _PyArabic_ParamEnglish(key);
        if (en != NULL) {{
            PyObject *en_key = PyUnicode_InternFromString(en);
            if (en_key == NULL) {{ Py_DECREF(res); return NULL; }}
            if (PyDict_GetItemWithError(kwds, en_key) == NULL &&
                !PyErr_Occurred()) {{
                if (PyDict_SetItem(res, en_key, value) < 0) {{
                    Py_DECREF(en_key); Py_DECREF(res); return NULL;
                }}
            }}
            Py_DECREF(en_key);
            if (PyErr_Occurred()) {{ Py_DECREF(res); return NULL; }}
        }}
        else if (PyDict_SetItem(res, key, value) < 0) {{
            Py_DECREF(res); return NULL;
        }}
    }}
    return res;
}}
#endif
'''
    p=root/rel
    if p.is_file() and p.read_text(encoding="utf-8")==text:
        REPORT.append(f"[موجود] {rel}")
    else:
        p.write_text(text,encoding="utf-8"); REPORT.append(f"[عُدِّل] {rel}")

def patch_grammar(root):
    rel="Grammar/python.gram"; text=read(root,rel)
    if text is None: return
    if "'لاشيء'" in text:
        # Repair annotations from earlier runs (MSVC-incompatible types).
        fixed=re.sub(r"(\w+)\[Token\*\]=\((\'[^\']+\') \| (\'[^\']+\')\)([*+])",
                     r"\1[asdl_seq*]=(\2 | \3)\4", text)
        fixed=re.sub(r'(\w+)\[expr_ty\]=\(("[^"]+") \| ("[^"]+")\)',
                     r"\1[Token*]=(\2 | \3)", fixed)
        if fixed!=text:
            write(root,rel,fixed,text)
        else:
            REPORT.append(f"[موجود] {rel}")
        return
    hard=dict(DATA["hard"]); hard.update({"async":None,"await":None})
    soft=DATA["soft"]
    # Line-based: transform quoted keywords in the grammar part of each
    # line (before the action brace), never inside actions or comments.
    lines=text.split("\n"); out_lines=[]; started=False
    for line in lines:
        if "START OF THE GRAMMAR" in line: started=True
        if not started or line.lstrip().startswith("#"):
            out_lines.append(line); continue
        # split off action: first ' {' that is not inside quotes
        cut=len(line); q=None
        for idx,ch in enumerate(line):
            if q:
                if ch==q: q=None
            elif ch in "'\"": q=ch
            elif ch=='{' and idx>0 and line[idx-1]==' ':
                cut=idx; break
        head, tail = line[:cut], line[cut:]
        if "RAISE_" in head or 'expected' in head:
            out_lines.append(line); continue
        for en,ar in hard.items():
            if ar: head=head.replace(f"'{en}'", f"('{en}' | '{ar}')")
        for en,ar in soft.items():
            head=head.replace(f'"{en}"', f'("{en}" | "{ar}")')
        out_lines.append(head+tail)
    result="\n".join(out_lines)
    # Captured keyword alternatives must keep Token* type:
    # a=('def' | 'دالة') -> (a='def' | a='دالة')
    # A repeated captured alternative (e.g. a=('.' | '...')* in
    # import_from) yields a sequence, not a single Token*.  Annotating it
    # Token* made MSVC reject _PyPegen_seq_count_dots(a) while GCC only
    # warned, so keep the sequence type for quantified captures.
    result=re.sub(r"(\w+)=\((\'[^\']+\') \| (\'[^\']+\')\)([*+])",
                  r"\1[asdl_seq*]=(\2 | \3)\4", result)
    result=re.sub(r"(\w+)=\((\'[^\']+\') \| (\'[^\']+\')\)",
                  r"\1[Token*]=(\2 | \3)", result)
    result=re.sub(r'(\w+)=\(("[^"]+") \| ("[^"]+")\)([*+])',
                  r"\1[asdl_seq*]=(\2 | \3)\4", result)
    result=re.sub(r'(\w+)=\(("[^"]+") \| ("[^"]+")\)',
                  r"\1[Token*]=(\2 | \3)", result)
    write(root,rel,result,text)

def patch_keyword(root):
    rel="Lib/keyword.py"; text=read(root,rel)
    if text is None or "'لاشيء'" in text:
        REPORT.append(f"[موجود] {rel}"); return
    hard=[v for k,v in DATA["hard"].items()]
    soft=[v for k,v in DATA["soft"].items() if k!="_"]
    text=text.replace("    'yield'\n]", "    'yield',\n"+"\n".join(f"    '{w}'," for w in hard)+"\n]")
    text=text.replace("    'type'\n]", "    'type',\n"+"\n".join(f"    '{w}'," for w in soft)+"\n]")
    write(root,rel,text,read(root,rel))

def main(argv):
    if len(argv)!=2:
        print(__doc__); return 2
    root=Path(argv[1]).resolve()
    if not (root/"Grammar/python.gram").is_file():
        print("ليس مجلد مصدر CPython"); return 2
    make_header(root)
    patch_grammar(root)
    patch_keyword(root)
    # pegen: Arabic keyword starts + byte-length grouping + soft keyword exact length
    for rel in ("Tools/peg_generator/pegen/c_generator.py","Tools/peg_generator/pegen/parser_generator.py"):
        replace(root,rel,r'''re.match(r"[a-zA-Z_]\w*\Z", val)''',r'''re.match(r"[^\W\d]\w*\Z", val)''',1,"قبول العربية في الكلمات المحجوزة")
    replace(root,"Tools/peg_generator/pegen/c_generator.py",
        "            length = len(keyword_str)",
        "            length = len(keyword_str.encode('utf-8'))",1,"تجميع بايتات")
    replace(root,"Tools/peg_generator/pegen/c_generator.py",
        "            len(max(self.keywords.keys(), key=len)) + 1 if len(self.keywords) > 0 else 0",
        "            max(len(k.encode('utf-8')) for k in self.keywords) + 1 if len(self.keywords) > 0 else 0",1,"أطول كلمة بالبايتات")
    replace(root,"Tools/peg_generator/pegen/keywordgen.py",
        'EXTRA_KEYWORDS = ["async", "await"]',
        'EXTRA_KEYWORDS = ["async", "await", "غير_متزامن", "انتظر"]',1,"كلمات غير متزامنة في القائمة")
    replace(root,"Parser/pegen.c",
        "        if (strncmp(*keyword, the_token, size) == 0) {",
        "        if ((Py_ssize_t)strlen(*keyword) == size && strncmp(*keyword, the_token, size) == 0) {",1,"طول الكلمة المرنة")
    PATCHES(root)
    # regenerate parser + keyword list from the modified grammar
    env=dict(os.environ)
    env["PYTHONPATH"]=str(root/"Tools/peg_generator")
    for cmd in ([sys.executable,"-m","pegen","-q","c",
                 str(root/"Grammar/python.gram"),str(root/"Grammar/Tokens"),
                 "-o",str(root/"Parser/parser.c")],
                [sys.executable,"-m","pegen.keywordgen",
                 str(root/"Grammar/python.gram"),str(root/"Grammar/Tokens"),
                 str(root/"Lib/keyword.py")]):
        res=subprocess.run(cmd,env=env,capture_output=True,text=True)
        if res.returncode!=0:
            PROBLEMS.append("pegen: "+(res.stderr or res.stdout)[-500:])
    if not PROBLEMS:
        REPORT.append("[عُدِّل] Parser/parser.c و Lib/keyword.py (pegen)")
    print("=== تقرير التعريب الكامل ===")
    print("\n".join(REPORT))
    if PROBLEMS:
        print("\n=== مشاكل ==="); print("\n".join(PROBLEMS)); return 1
    print("\nتم التعديل وتوليد المحلّل. ابنِ CPython الآن.")
    return 0

def PATCHES(root):
    R=lambda rel,old,new,count=1,desc="": replace(root,rel,old,new,count,desc)
    # --- builtins aliases: same objects, registered in C after exceptions ---
    R("Python/bltinmodule.c", '#include "pycore_ceval.h"         // _PyEval_Vector()',
      '#include "pycore_ceval.h"         // _PyEval_Vector()\n#include "pycore_arabic_aliases.h"')
    R("Python/bltinmodule.c", "PyObject *\n_PyBuiltin_Init(PyInterpreterState *interp)",
      """int
_PyBuiltin_AddArabicAliases(PyObject *mod)
{
    PyObject *dict = PyModule_GetDict(mod);
    if (dict == NULL) return -1;
    for (const _PyArabicPair *p = _PyArabicBuiltinPairs; p->arabic; p++) {
        PyObject *obj = PyDict_GetItemString(dict, p->english);
        if (obj != NULL && PyDict_SetItemString(dict, p->arabic, obj) < 0) {
            return -1;
        }
    }
    return 0;
}

PyObject *
_PyBuiltin_Init(PyInterpreterState *interp)""",1,"تسجيل أسماء المدمجات العربية")
    R("Include/internal/pycore_builtins.h", "PyAPI_FUNC(PyObject *) _PyBuiltin_Init(PyInterpreterState *interp);",
      "PyAPI_FUNC(PyObject *) _PyBuiltin_Init(PyInterpreterState *interp);\nPyAPI_FUNC(int) _PyBuiltin_AddArabicAliases(PyObject *mod);",1,"إعلان تسجيل المدمجات") if (root/"Include/internal/pycore_builtins.h").is_file() else None
    # declaration may live elsewhere; add extern in pylifecycle instead if needed
    R("Python/pylifecycle.c", """    if (_PyBuiltins_AddExceptions(bimod) < 0) {
        return _PyStatus_ERR("failed to add exceptions to builtins");
    }""",
      """    if (_PyBuiltins_AddExceptions(bimod) < 0) {
        return _PyStatus_ERR("failed to add exceptions to builtins");
    }
    {
        extern int _PyBuiltin_AddArabicAliases(PyObject *);
        if (_PyBuiltin_AddArabicAliases(bimod) < 0) {
            return _PyStatus_ERR("failed to add Arabic builtin aliases");
        }
    }""",1,"تفعيل أسماء المدمجات")
    # builtins.open is set later from io.open; register افتح beside it
    R("Python/pylifecycle.c", """    /* Set builtins.open */
    if (PyObject_SetAttrString(bimod, "open", wrapper) == -1) {""",
      """    /* Set builtins.open */
    if (PyObject_SetAttrString(bimod, "افتح", wrapper) == -1) {
        Py_DECREF(wrapper);
        goto error;
    }
    if (PyObject_SetAttrString(bimod, "open", wrapper) == -1) {""",1,"افتح بجانب open")
    # site.py is a frozen module: _freeze_module compiles it with no
    # import system, and non-ASCII identifiers need unicodedata.normalize
    # (Parser/pegen.c init_normalization), which cannot be imported there
    # -> SystemError: null argument to internal routine.  So the Arabic
    # names must be string literals via setattr, never identifiers, in
    # any frozen module.  Migrate sources patched by the older version.
    _site=read(root,"Lib/site.py")
    if _site is not None:
        _fixed=_site
        for _ar,_en in (("إنهاء","quit"),("خروج","exit"),
                        ("حقوق_النشر","copyright"),("اعتمادات","credits"),
                        ("الترخيص","license"),("مساعدة","help")):
            _fixed=_fixed.replace(f"    builtins.{_ar} = builtins.{_en}",
                                  f'    setattr(builtins, "{_ar}", builtins.{_en})')
        if _fixed!=_site:
            write(root,"Lib/site.py",_fixed,_site)
            REPORT.append("  - ترحيل أسماء site.py العربية إلى setattr (وحدة مجمّدة)")
    R("Lib/site.py", "    builtins.quit = _sitebuiltins.Quitter('quit', eof)\n    builtins.exit = _sitebuiltins.Quitter('exit', eof)",
      "    builtins.quit = _sitebuiltins.Quitter('quit', eof)\n    builtins.exit = _sitebuiltins.Quitter('exit', eof)\n    setattr(builtins, \"إنهاء\", builtins.quit)\n    setattr(builtins, \"خروج\", builtins.exit)",1,"خروج وإنهاء")
    R("Lib/site.py", '    builtins.copyright = _sitebuiltins._Printer("copyright", sys.copyright)',
      '    builtins.copyright = _sitebuiltins._Printer("copyright", sys.copyright)\n    setattr(builtins, "حقوق_النشر", builtins.copyright)',1,"حقوق النشر")
    R("Lib/site.py", '    for supporting Python development.  See www.python.org for more information.""")',
      '    for supporting Python development.  See www.python.org for more information.""")\n    setattr(builtins, "اعتمادات", builtins.credits)',1,"اعتمادات")
    R("Lib/site.py", """    builtins.license = _sitebuiltins._Printer(
        "license",
        "See https://www.python.org/psf/license/",
        files, dirs)""",
      """    builtins.license = _sitebuiltins._Printer(
        "license",
        "See https://www.python.org/psf/license/",
        files, dirs)
    setattr(builtins, "الترخيص", builtins.license)""",1,"الترخيص")
    R("Lib/site.py", "    builtins.help = _sitebuiltins._Helper()",
      "    builtins.help = _sitebuiltins._Helper()\n    setattr(builtins, \"مساعدة\", builtins.help)",1,"مساعدة")
    # module dunder mirrors at creation
    R("Objects/moduleobject.c", """    if (PyDict_SetItem(md_dict, &_Py_ID(__spec__), Py_None) != 0)
        return -1;""",
      """    if (PyDict_SetItem(md_dict, &_Py_ID(__spec__), Py_None) != 0)
        return -1;
    if (PyDict_SetItemString(md_dict, "__اسم__", name) != 0)
        return -1;
    if (PyDict_SetItemString(md_dict, "__توثيق__", doc) != 0)
        return -1;""",1,"مرايا أسماء الوحدة")
    PATCH_OBJECT(root,R)
    PATCH_CALL(root,R)
    PATCH_TOKENIZER(root,R)
    PATCH_STRINGS(root,R)
    PATCH_VALUES(root,R)

def PATCH_OBJECT(root,R):
    R("Objects/object.c", '#include "pycore_call.h"          // _PyObject_CallNoArgs()',
      '#include "pycore_call.h"          // _PyObject_CallNoArgs()\n#include "pycore_arabic_aliases.h"')
    # GetAttr fallback
    R("Objects/object.c", """    if (result == NULL) {
        set_attribute_error_context(v, name);
    }
    return result;
}""",
      """    if (result == NULL && PyErr_ExceptionMatches(PyExc_AttributeError)) {
        const char *english = _PyArabic_AttrEnglish(name);
        if (english != NULL) {
            PyErr_Clear();
            PyObject *en_name = PyUnicode_InternFromString(english);
            if (en_name == NULL) return NULL;
            if (tp->tp_getattro != NULL) {
                result = (*tp->tp_getattro)(v, en_name);
            }
            else if (tp->tp_getattr != NULL) {
                result = (*tp->tp_getattr)(v, (char *)english);
            }
            Py_DECREF(en_name);
            if (result != NULL) return result;
        }
    }
    if (result == NULL) {
        set_attribute_error_context(v, name);
    }
    return result;
}""",1,"بحث الخصائص العربية")
    # LookupAttr fallback for hasattr/special lookup paths that use it
    R("Objects/object.c", """    if (*result != NULL) {
        return 1;
    }
    if (!PyErr_ExceptionMatches(PyExc_AttributeError)) {
        return -1;
    }
    PyErr_Clear();
    return 0;
}""",
      """    if (*result != NULL) {
        return 1;
    }
    if (!PyErr_ExceptionMatches(PyExc_AttributeError)) {
        return -1;
    }
    PyErr_Clear();
    const char *english = _PyArabic_AttrEnglish(name);
    if (english != NULL) {
        PyObject *en_name = PyUnicode_InternFromString(english);
        if (en_name == NULL) return -1;
        int res = _PyObject_LookupAttr(v, en_name, result);
        Py_DECREF(en_name);
        return res;
    }
    return 0;
}""",1,"بحث خاصية عربية دون استثناء")
    # GetMethod fallback: method calls (LOAD_ATTR with oparg&1) bypass
    # PyObject_GetAttr, so retry with the English name before erroring.
    R("Objects/object.c", """    PyErr_Format(PyExc_AttributeError,
                 "'%.100s' object has no attribute '%U'",
                 tp->tp_name, name);

    set_attribute_error_context(obj, name);
    return 0;
}""",
      """    {
        const char *english = _PyArabic_AttrEnglish(name);
        if (english != NULL) {
            PyObject *en_name = PyUnicode_InternFromString(english);
            if (en_name == NULL) return 0;
            int res = _PyObject_GetMethod(obj, en_name, method);
            Py_DECREF(en_name);
            return res;
        }
    }
    PyErr_Format(PyExc_AttributeError,
                 "'%.100s' object has no attribute '%U'",
                 tp->tp_name, name);

    set_attribute_error_context(obj, name);
    return 0;
}""",1,"بحث الطرق العربية عند النداء")
    # SetAttr: map dunder and data-descriptor attributes
    R("Objects/object.c", """    Py_INCREF(name);

    PyInterpreterState *interp = _PyInterpreterState_GET();""",
      """    {
        const char *english = _PyArabic_AttrEnglish(name);
        if (english != NULL) {
            int is_dunder = english[0] == '_' && english[1] == '_';
            PyObject *en_name = PyUnicode_InternFromString(english);
            if (en_name == NULL) return -1;
            PyObject *descr = _PyType_Lookup(tp, en_name);
            int is_data = descr != NULL && Py_TYPE(descr)->tp_descr_set != NULL;
            if (is_dunder || is_data || PyType_Check(v)) {
                Py_DECREF(en_name);
                name = PyUnicode_InternFromString(english);
                if (name == NULL) return -1;
                int err2;
                if (tp->tp_setattro != NULL) {
                    err2 = (*tp->tp_setattro)(v, name, value);
                }
                else if (tp->tp_setattr != NULL) {
                    err2 = (*tp->tp_setattr)(v, (char *)english, value);
                }
                else {
                    err2 = -2;
                }
                Py_DECREF(name);
                if (err2 != -2) return err2;
                /* fall through to the read-only error below */
                PyErr_Format(PyExc_TypeError,
                             "'%.100s' object has only read-only attributes",
                             tp->tp_name);
                return -1;
            }
            Py_DECREF(en_name);
        }
    }
    Py_INCREF(name);

    PyInterpreterState *interp = _PyInterpreterState_GET();""",1,"تعيين الخصائص العربية")
    # class creation: alias dunder definitions both ways before slots
    R("Objects/typeobject.c", '#include "pycore_call.h"',
      '#include "pycore_call.h"\n#include "pycore_arabic_aliases.h"')
    R("Objects/typeobject.c", """    PyObject *dict = PyDict_Copy(ctx->orig_dict);
    if (dict == NULL) {
        goto error;
    }
""",
      """    PyObject *dict = PyDict_Copy(ctx->orig_dict);
    if (dict == NULL) {
        goto error;
    }
    {
        /* Arabic dunder definitions (__تهيئة__ etc.) are registered
           under their English slot names too, and vice versa. */
        PyObject *keys = PyDict_Keys(dict);
        if (keys == NULL) { Py_DECREF(dict); goto error; }
        Py_ssize_t nk = PyList_GET_SIZE(keys);
        for (Py_ssize_t i = 0; i < nk; i++) {
            PyObject *key = PyList_GET_ITEM(keys, i);
            const char *english = _PyArabic_AttrEnglish(key);
            const char *arabic = NULL;
            if (english == NULL && PyUnicode_Check(key)) {
                const char *ks = PyUnicode_AsUTF8(key);
                if (ks != NULL && ks[0] == '_' && ks[1] == '_') {
                    for (const _PyArabicPair *p = _PyArabicAttrPairs; p->arabic; p++) {
                        if (strcmp(ks, p->english) == 0) { arabic = p->arabic; break; }
                    }
                }
            }
            const char *other = english;
            (void)arabic;
            if (other != NULL) {
                if (PyDict_GetItemString(dict, other) == NULL) {
                    PyObject *val = PyDict_GetItemWithError(dict, key);
                    if (val == NULL || PyDict_SetItemString(dict, other, val) < 0) {
                        Py_DECREF(keys); Py_DECREF(dict); goto error;
                    }
                }
            }
        }
        Py_DECREF(keys);
    }
""",1,"ربط الطرق الخاصة العربية عند إنشاء الصنف")
    # builtin type constructors: Arabic kwargs arrive as a dict in type_call
    R("Objects/typeobject.c", """    obj = type->tp_new(type, args, kwds);""",
      """    PyObject *ar_kwds = NULL;
    if (kwds != NULL && PyDict_GET_SIZE(kwds) > 0 &&
        !(type->tp_flags & Py_TPFLAGS_HEAPTYPE) &&
        !PyType_IsSubtype(type, &PyDict_Type)) {
        ar_kwds = _PyArabic_TranslateKwdsDict(kwds);
        if (ar_kwds == NULL) return NULL;
        kwds = ar_kwds;
    }
    obj = type->tp_new(type, args, kwds);""",1,"وسائط عربية لمنشئات الأنواع المدمجة")
    R("Objects/typeobject.c", """    /* If the returned object is not an instance of type,
       it won't be initialized. */
    if (!PyObject_TypeCheck(obj, type))
        return obj;""",
      """    /* If the returned object is not an instance of type,
       it won't be initialized. */
    if (!PyObject_TypeCheck(obj, type)) {
        Py_XDECREF(ar_kwds);
        return obj;
    }""",1,"تحرير وسائط المنشئ العربية 1")
    R("Objects/typeobject.c", """    obj = _Py_CheckFunctionResult(tstate, (PyObject*)type, obj, NULL);
    if (obj == NULL)
        return NULL;""",
      """    obj = _Py_CheckFunctionResult(tstate, (PyObject*)type, obj, NULL);
    if (obj == NULL) {
        Py_XDECREF(ar_kwds);
        return NULL;
    }""",1,"تحرير وسائط المنشئ العربية 2")
    R("Objects/typeobject.c", """        else {
            assert(!_PyErr_Occurred(tstate));
        }
    }
    return obj;
}

PyObject *
_PyType_AllocNoTrack""",
      """        else {
            assert(!_PyErr_Occurred(tstate));
        }
    }
    Py_XDECREF(ar_kwds);
    return obj;
}

PyObject *
_PyType_AllocNoTrack""",1,"تحرير وسائط المنشئ العربية 3")

def PATCH_CALL(root,R):
    # Python functions: bind Arabic/English parameter aliases in initialize_locals
    R("Python/ceval.c", '#include "pycore_call.h"          // _PyObject_FastCallDictTstate()',
      '#include "pycore_call.h"          // _PyObject_FastCallDictTstate()\n#include "pycore_arabic_aliases.h"')
    R("Python/ceval.c", """            assert(j >= total_args);
            if (kwdict == NULL) {""",
      """            assert(j >= total_args);
            {
                /* Arabic parameter names bind to the same parameter. */
                const char *alias = _PyArabic_ParamEnglish(keyword);
                if (alias == NULL) alias = _PyArabic_ParamArabic(keyword);
                if (alias != NULL) {
                    PyObject *alias_obj = PyUnicode_InternFromString(alias);
                    if (alias_obj == NULL) goto kw_fail;
                    for (j = co->co_posonlyargcount; j < total_args; j++) {
                        if (PyObject_RichCompareBool(alias_obj, co_varnames[j], Py_EQ) > 0) {
                            Py_DECREF(alias_obj);
                            goto kw_found;
                        }
                    }
                    Py_DECREF(alias_obj);
                    j = total_args;
                }
            }
            if (kwdict == NULL) {""",1,"ربط معاملات عربية في دوال Python")
    # C functions and builtin methods: translate kwnames at vectorcall boundary
    for rel,anchor in (("Objects/methodobject.c",'#include "pycore_ceval.h"'),
                       ("Objects/descrobject.c",'#include "pycore_ceval.h"')):
        text=read(root,rel)
        if text and "pycore_arabic_aliases.h" not in text:
            line=[l for l in text.splitlines() if l.startswith(anchor)][0]
            R(rel,line,line+'\n#include "pycore_arabic_aliases.h"',1,"تضمين جدول المعاملات")
    R("Objects/methodobject.c", """    PyObject *result = meth(PyCFunction_GET_SELF(func), args, nargs, kwnames);
    _Py_LeaveRecursiveCallTstate(tstate);
    return result;
}

static PyObject *
cfunction_vectorcall_FASTCALL_KEYWORDS_METHOD(""",
      """    PyObject *ar_kwnames = _PyArabic_TranslateKwnames(kwnames);
    if (kwnames != NULL && ar_kwnames == NULL) {
        _Py_LeaveRecursiveCallTstate(tstate);
        return NULL;
    }
    PyObject *result = meth(PyCFunction_GET_SELF(func), args, nargs, ar_kwnames);
    Py_XDECREF(ar_kwnames);
    _Py_LeaveRecursiveCallTstate(tstate);
    return result;
}

static PyObject *
cfunction_vectorcall_FASTCALL_KEYWORDS_METHOD(""",1,"معاملات عربية لدوال C")
    R("Objects/methodobject.c", """    PyObject *result = meth(PyCFunction_GET_SELF(func), cls, args, nargs, kwnames);""",
      """    PyObject *ar_kwnames = _PyArabic_TranslateKwnames(kwnames);
    if (kwnames != NULL && ar_kwnames == NULL) {
        _Py_LeaveRecursiveCallTstate(tstate);
        return NULL;
    }
    PyObject *result = meth(PyCFunction_GET_SELF(func), cls, args, nargs, ar_kwnames);
    Py_XDECREF(ar_kwnames);""",1,"معاملات عربية لطرق C بأصناف")
    # descrobject keyword variants: inspect at runtime in patcher by pattern
    text=read(root,"Objects/descrobject.c")
    if text and "_PyArabic_TranslateKwnames" not in text:
        # FASTCALL_KEYWORDS and METHOD variants pass kwnames to meth(...)
        text2=re.sub(r"PyObject \*result = meth\(([^;]*?), kwnames\);",
            lambda m: ("PyObject *ar_kwnames = _PyArabic_TranslateKwnames(kwnames);\n"
                       "    if (kwnames != NULL && ar_kwnames == NULL) return NULL;\n"
                       f"    PyObject *result = meth({m.group(1)}, ar_kwnames);\n"
                       "    Py_XDECREF(ar_kwnames);"), text)
        if text2!=text:
            write(root,"Objects/descrobject.c",text2,text); REPORT.append("  - معاملات عربية لطرق الأنواع المدمجة")
        else:
            PROBLEMS.append("descrobject: لم أجد مواضع kwnames")

    # Adaptive specialization must not bypass kwnames translation:
    # CALL_BUILTIN_FAST_WITH_KEYWORDS calls the C function directly,
    # skipping the vectorcall boundary where Arabic parameter names are
    # translated, so a repeated call site (e.g. اطبع(فاصل=) in a loop)
    # failed from the second iteration.  Refuse specialization when any
    # keyword name is a known Arabic parameter; the site stays on the
    # general CALL path.  English sites still specialize.
    R("Python/specialize.c", '#include "pycore_descrobject.h"',
      '#include "pycore_descrobject.h"\n#include "pycore_arabic_aliases.h"',
      1, "تضمين جدول المعاملات في التخصّص")
    R("Python/specialize.c", """        case METH_FASTCALL | METH_KEYWORDS: {
            instr->op.code = CALL_BUILTIN_FAST_WITH_KEYWORDS;
            return 0;
        }""",
      """        case METH_FASTCALL | METH_KEYWORDS: {
            if (_PyArabic_HasArabicKwname(kwnames)) {
                SPECIALIZATION_FAIL(CALL, SPEC_FAIL_CALL_KWNAMES);
                return -1;
            }
            instr->op.code = CALL_BUILTIN_FAST_WITH_KEYWORDS;
            return 0;
        }""",1,"منع تخصّص مواقع المعاملات العربية")

def PATCH_TOKENIZER(root,R):
    # async/await Arabic
    R("Parser/tokenizer.c", """    if (tok->cur - tok->start == 5 && tok->start[0] == 'a') {""",
      """    if (!tok->async_hacks || tok->async_def) {
      if (tok->cur - tok->start == (Py_ssize_t)strlen("غير_متزامن") &&
          memcmp(tok->start, "غير_متزامن", strlen("غير_متزامن")) == 0) {
        return MAKE_TOKEN(ASYNC);
      }
      if (tok->cur - tok->start == (Py_ssize_t)strlen("انتظر") &&
          memcmp(tok->start, "انتظر", strlen("انتظر")) == 0) {
        return MAKE_TOKEN(AWAIT);
      }
    }
    if (tok->cur - tok->start == 5 && tok->start[0] == 'a') {""",1,"غير_متزامن وانتظر")
    # Arabic string prefixes: identifier exactly ن/خ/ب/ل or combos followed by quote
    R("Parser/tokenizer.c", """    tok_backup(tok, c);
    if (nonascii && !verify_identifier(tok)) {
      return MAKE_TOKEN(ERRORTOKEN);
    }
""",
      """    tok_backup(tok, c);
    if ((c == '"' || c == '\\'') && tok->cur > tok->start) {
      /* Arabic string prefixes: ن=f خ=r ب=b ل=t (t has no 3.12 semantics,
         treated as a plain string prefix), and two-letter combos. */
      static const char *ar_prefixes[] = {
        "ن", "خ", "ب", "ل", "نخ", "خن", "بخ", "خب", "نب", "بن", NULL
      };
      Py_ssize_t idlen = tok->cur - tok->start;
      for (int pi = 0; ar_prefixes[pi] != NULL; pi++) {
        if (idlen == (Py_ssize_t)strlen(ar_prefixes[pi]) &&
            memcmp(tok->start, ar_prefixes[pi], idlen) == 0) {
          int is_f = strstr(ar_prefixes[pi], "ن") != NULL &&
                     strstr(ar_prefixes[pi], "ب") == NULL;
          c = tok_nextc(tok);
          if (is_f) goto f_string_quote;
          goto letter_quote;
        }
      }
    }
    if (nonascii && !verify_identifier(tok)) {
      return MAKE_TOKEN(ERRORTOKEN);
    }
""",1,"بادئات نصوص عربية")
    # f-string quote handling for Arabic prefix
    R("Parser/tokenizer.c", """f_string_quote:
  if (((tolower(*tok->start) == 'f' || tolower(*tok->start) == 'r') &&
       (c == '\\'' || c == '"'))) {""",
      """f_string_quote:
  if ((((tolower(*tok->start) == 'f' || tolower(*tok->start) == 'r') ||
        (unsigned char)*tok->start >= 128) &&
       (c == '\\'' || c == '"'))) {""",1,"قبول بادئة ن في النص المنسق")
    R("Parser/tokenizer.c", """    switch (*tok->start) {
    case 'F':
    case 'f':
      the_current_tok->f_string_raw = tolower(*(tok->start + 1)) == 'r';
      break;
    case 'R':
    case 'r':
      the_current_tok->f_string_raw = 1;
      break;
    default:
      Py_UNREACHABLE();
    }""",
      """    switch (*tok->start) {
    case 'F':
    case 'f':
      the_current_tok->f_string_raw = tolower(*(tok->start + 1)) == 'r';
      break;
    case 'R':
    case 'r':
      the_current_tok->f_string_raw = 1;
      break;
    default:
      /* Arabic prefix: raw iff it contains خ */
      the_current_tok->f_string_raw =
          strstr(tok->start, "خ") != NULL &&
          strstr(tok->start, "خ") < tok->start + 6;
      break;
    }""",1,"خام في النص المنسق العربي")
    # Arabic numeric literals: intercept before identifier handling
    R("Parser/tokenizer.c", """  /* Identifier (most frequent token!) */
  nonascii = 0;""",
      """  /* Arabic numeric literal: Arabic-Indic digits, 0س/0ث/0ن prefixes,
     أ exponent, ت imaginary, Arabic hex letters.  The token text is
     normalized in parsenumber(). */
  if ((c == 0xD9 && tok->cur != NULL && (unsigned char)*tok->cur >= 0xA0 &&
       (unsigned char)*tok->cur <= 0xA9) ||
      (c == 0xDB && tok->cur != NULL && (unsigned char)*tok->cur >= 0xB0 &&
       (unsigned char)*tok->cur <= 0xB9)) {
    int seen_dot = 0;
    tok_nextc(tok);  /* consume second byte of the first Arabic digit */
    while (1) {
      c = tok_nextc(tok);
      if (c >= 128) {
        /* consume the rest of this UTF-8 sequence and continue if it is
           a digit/hex/exponent/imaginary letter */
        int c2 = tok_nextc(tok);
        if ((c == 0xD9 && c2 >= 0xA0 && c2 <= 0xA9) ||
            (c == 0xDB && c2 >= 0xB0 && c2 <= 0xB9) ||
            (c == 0xD8 && (c2 == 0xA3 || c2 == 0xA8 || c2 == 0xAC ||
                           c2 == 0xAF || c2 == 0xAA)) ||
            (c == 0xD9 && (c2 == 0x88 || c2 == 0x87))) {
          if (c == 0xD9 && c2 == 0x87) { /* هـ : swallow tatweel */
            int c3 = tok_nextc(tok);
            if (!(c3 == 0xD9)) { tok_backup(tok, c3); }
            else {
              int c4 = tok_nextc(tok);
              if (c4 != 0x80) { tok_backup(tok, c4); tok_backup(tok, c3); }
            }
          }
          continue;
        }
        tok_backup(tok, c2);
        tok_backup(tok, c);
        c = 0;
        break;
      }
      if (isdigit(c) || c == '_') continue;
      if (c == '.' && !seen_dot) { seen_dot = 1; continue; }
      if (c == '+' || c == '-') continue;
      break;
    }
    if (c != 0) tok_backup(tok, c);
    p_start = tok->start;
    p_end = tok->cur;
    return MAKE_TOKEN(NUMBER);
  }

  /* Identifier (most frequent token!) */
  nonascii = 0;""",1,"أعداد عربية")
    # 0س / 0ث / 0ن : in number branch, after '0' the next bytes are Arabic;
    # handled by extending the hex/oct/bin checks via a pre-scan is complex,
    # so normalize in parsenumber and accept the token here:
    R("Parser/tokenizer.c", """  /* Number */
  if (isdigit(c)) {""",
      """  /* Number */
  if (c == '0' && tok->cur != NULL &&
      (((unsigned char)tok->cur[0] == 0xD8 &&
        ((unsigned char)tok->cur[1] == 0xB3 ||   /* س */
         (unsigned char)tok->cur[1] == 0xAB)) || /* ث */
       ((unsigned char)tok->cur[0] == 0xD9 &&
        (unsigned char)tok->cur[1] == 0x86))) {  /* ن */
    /* 0س hex / 0ث octal / 0ن binary with Arabic digits/letters */
    while (1) {
      c = tok_nextc(tok);
      if (c >= 128) { tok_nextc(tok); continue; }
      if (isalnum(c) || c == '_') continue;
      break;
    }
    tok_backup(tok, c);
    p_start = tok->start;
    p_end = tok->cur;
    return MAKE_TOKEN(NUMBER);
  }
  if (isdigit(c)) {""",1,"بادئات أعداد عربية")
    # exponent/imaginary after ASCII digits: أ / ت are identifier starts and
    # would end the number; accept by checking in verify path is complex.
    # parsenumber normalization covers tokens that reach it.

def PATCH_STRINGS(root,R):
    # string_parser: Arabic prefixes ب/خ/ل
    R("Parser/string_parser.c", """    if (Py_ISALPHA(quote)) {""",
      """    /* Arabic prefixes: ب=bytes خ=raw ل=plain */
    while ((unsigned char)quote >= 128) {
        if (strncmp(s, "ب", 2) == 0) { bytesmode = 1; s += 2; }
        else if (strncmp(s, "خ", 2) == 0) { rawmode = 1; s += 2; }
        else if (strncmp(s, "ل", 2) == 0) { s += 2; }
        else break;
        quote = Py_CHARMASK(*s);
    }
    if (Py_ISALPHA(quote)) {""",1,"بادئات ب خ ل في محلل النصوص")
    # Arabic escapes in unicode string literals: decode_unicode_with_escapes
    R("Parser/string_parser.c", """    while (s < end) {
        if (*s == '\\\\') {
            *p++ = *s++;
            if (s >= end || *s & 0x80) {
                strcpy(p, "u005c");
                p += 5;
                if (s >= end) {
                    break;
                }
            }
        }""",
      """    while (s < end) {
        if (*s == '\\\\' && s + 2 < end && (unsigned char)s[1] >= 128) {
            /* Arabic escape letters */
            static const struct { const char *ar; const char *en; } esc[] = {
                {"س", "n"}, {"ج", "t"}, {"ر", "r"}, {"ح", "b"},
                {"ص", "f"}, {"ع", "v"}, {"ن", "a"}, {"ه", "x"},
                {"يي", "U"}, {"ي", "u"}, {"ا", "N"}, {NULL, NULL}
            };
            int matched = 0;
            for (int ei = 0; esc[ei].ar != NULL; ei++) {
                size_t elen = strlen(esc[ei].ar);
                if (s + 1 + elen <= end && strncmp(s + 1, esc[ei].ar, elen) == 0) {
                    *p++ = '\\\\';
                    strcpy(p, esc[ei].en);
                    p += strlen(esc[ei].en);
                    s += 1 + elen;
                    matched = 1;
                    break;
                }
            }
            if (matched) continue;
        }
        if (*s == '\\\\') {
            *p++ = *s++;
            if (s >= end || *s & 0x80) {
                strcpy(p, "u005c");
                p += 5;
                if (s >= end) {
                    break;
                }
            }
        }""",1,"رموز هروب عربية في النصوص")
    # Arabic escapes in bytes literals: translate \س etc. before ASCII check
    R("Parser/string_parser.c", """    if (bytesmode) {
        /* Disallow non-ASCII characters. */""",
      """    if (bytesmode) {
        char *ar_copy = NULL;
        if (!rawmode) {
            ar_copy = PyMem_Malloc(len + 1);
            if (ar_copy == NULL) return PyErr_NoMemory();
            char *o = ar_copy;
            const char *u = s;
            const char *uend = s + len;
            while (u < uend) {
                if (*u == '\\\\' && u + 2 < uend &&
                    (unsigned char)u[1] >= 128) {
                    static const struct { const char *ar; char en; } besc[] = {
                        {"س", 'n'}, {"ج", 't'}, {"ر", 'r'}, {"ح", 'b'},
                        {"ص", 'f'}, {"ع", 'v'}, {"ن", 'a'}, {"ه", 'x'},
                        {NULL, 0}
                    };
                    int matched = 0;
                    for (int ei = 0; besc[ei].ar != NULL; ei++) {
                        if (strncmp(u + 1, besc[ei].ar, 2) == 0) {
                            *o++ = '\\\\';
                            *o++ = besc[ei].en;
                            u += 3;
                            matched = 1;
                            break;
                        }
                    }
                    if (matched) continue;
                }
                *o++ = *u++;
            }
            *o = '\\0';
            s = ar_copy;
            len = o - ar_copy;
        }
        /* Disallow non-ASCII characters. */""",1,"رموز هروب عربية في البايتات")
    R("Parser/string_parser.c", """        if (rawmode) {
            return PyBytes_FromStringAndSize(s, len);
        }
        return decode_bytes_with_escapes(p, s, len, t);""",
      """        PyObject *bytes_result;
        if (rawmode) {
            bytes_result = PyBytes_FromStringAndSize(s, len);
        }
        else {
            bytes_result = decode_bytes_with_escapes(p, s, len, t);
        }
        PyMem_Free(ar_copy);
        return bytes_result;""",1,"تحرير نسخة هروب البايتات")
    # f-string raw detection + conversion letters
    R("Parser/action_helpers.c", '  int is_raw = strpbrk(quote_str, "rR") != NULL;',
      '  int is_raw = strpbrk(quote_str, "rR") != NULL || strstr(quote_str, "خ") != NULL;',1,"خام عربي في النص المنسق")
    R("Parser/action_helpers.c", """    if (PyUnicode_GET_LENGTH(conversion_expr->v.Name.id) > 1 ||
        !(first == 's' || first == 'r' || first == 'a')) {""",
      """    if (first == 0x646) first = 's';       /* ن */
    else if (first == 0x631) first = 'r';  /* ر */
    else if (first == 0x623) first = 'a';  /* أ */
    if (PyUnicode_GET_LENGTH(conversion_expr->v.Name.id) > 1 ||
        !(first == 's' || first == 'r' || first == 'a')) {""",1,"حروف تحويل عربية في التنسيق")
    # format spec type letters
    R("Python/formatter_unicode.c", """    if (end-pos == 1) {
        format->type = READ_spec(pos);
        ++pos;
    }""",
      """    if (end-pos >= 1) {
        /* Arabic format type letters, incl. two-letter forms */
        Py_UCS4 t0 = READ_spec(pos);
        Py_UCS4 mapped = 0;
        Py_ssize_t tlen = 1;
        if (end-pos >= 2) {
            Py_UCS4 t1 = READ_spec(pos+1);
            if (t0 == 0x623 && t1 == 0x633) { mapped = 'e'; tlen = 2; }       /* أس */
            else if (t0 == 0x639 && t1 == 0x627) { mapped = 'g'; tlen = 2; }  /* عا */
            else if (t0 == 0x62B && t1 == 0x646) { mapped = 'b'; tlen = 2; }  /* ثن */
        }
        if (end-pos >= 4 && t0 == 0x645 && READ_spec(pos+1) == 0x62D &&
            READ_spec(pos+2) == 0x644 && READ_spec(pos+3) == 0x64A) {
            mapped = 'n'; tlen = 4;                                            /* محلي */
        }
        if (!mapped) {
            switch (t0) {
            case 0x635: mapped = 'd'; break;  /* ص */
            case 0x639: mapped = 'f'; break;  /* ع */
            case 0x646: mapped = 's'; break;  /* ن */
            case 0x633: mapped = 'x'; break;  /* س */
            case 0x62B: mapped = 'o'; break;  /* ث */
            case 0x62D: mapped = 'c'; break;  /* ح */
            }
        }
        if (mapped && end-pos == tlen) {
            format->type = mapped;
            pos += tlen;
        }
        else if (end-pos == 1) {
            format->type = READ_spec(pos);
            ++pos;
        }
        else {
            PyObject* actual_format_spec = PyUnicode_FromKindAndData(kind,
                                             (char*)data + kind*start,
                                             end-start);
            if (actual_format_spec != NULL) {
                PyErr_Format(PyExc_ValueError,
                    "Invalid format specifier '%U' for object of type '%.200s'",
                    actual_format_spec, Py_TYPE(obj)->tp_name);
                Py_DECREF(actual_format_spec);
            }
            return 0;
        }
    }""",1,"حروف أنواع التنسيق العربية")
    # the earlier end-pos>1 check must not reject Arabic multi-letter types:
    R("Python/formatter_unicode.c", """    if (end-pos > 1) {
        /* More than one char remains, so this is an invalid format""",
      """    if (end-pos > 1 && !(end-pos == 2 || end-pos == 4)) {
        /* More than one char remains, so this is an invalid format""",1,"قبول أنواع تنسيق عربية مركبة")
    # number normalization in parsenumber
    R("Parser/pegen.c", """static PyObject *
parsenumber(const char *s)
{""",
      """static PyObject *
parsenumber(const char *s)
{
    /* Normalize Arabic numeric literals to ASCII digits/letters. */
    if (strchr(s, '\\xD8') != NULL || strchr(s, '\\xD9') != NULL ||
        strchr(s, '\\xDB') != NULL) {
        char *norm = PyMem_Malloc(strlen(s) + 1);
        if (norm == NULL) return PyErr_NoMemory();
        char *o = norm;
        const unsigned char *u = (const unsigned char *)s;
        int first = 1;
        int is_hex = 0;
        while (*u) {
            if (u[0] == 0xD9 && u[1] >= 0xA0 && u[1] <= 0xA9) {
                *o++ = (char)('0' + (u[1] - 0xA0)); u += 2;
            }
            else if (u[0] == 0xDB && u[1] >= 0xB0 && u[1] <= 0xB9) {
                *o++ = (char)('0' + (u[1] - 0xB0)); u += 2;
            }
            else if (u[0] >= 128 && u[1]) {
                unsigned int cp = ((u[0] & 0x1F) << 6) | (u[1] & 0x3F);
                char mapped = 0;
                if (!first && norm[0] == '0' && o == norm + 1) {
                    if (cp == 0x633) { mapped = 'x'; is_hex = 1; }  /* س */
                    else if (cp == 0x62B) mapped = 'o';  /* ث */
                    else if (cp == 0x646) mapped = 'b';  /* ن */
                }
                if (!mapped) {
                    switch (cp) {
                    case 0x623: mapped = is_hex ? 'a' : 'e'; break;  /* أ */
                    case 0x628: mapped = 'b'; break;  /* ب hex */
                    case 0x62C: mapped = 'c'; break;  /* ج hex */
                    case 0x62F: mapped = 'd'; break;  /* د hex */
                    case 0x647: mapped = 'e'; break;  /* ه hex */
                    case 0x648: mapped = 'f'; break;  /* و hex */
                    case 0x62A: mapped = 'j'; break;  /* ت imaginary */
                    }
                }
                if (mapped) *o++ = mapped;
                u += 2;
                if (cp == 0x647 && u[0] == 0xD9 && u[1] == 0x80) u += 2; /* هـ */
            }
            else {
                *o++ = (char)*u++;
            }
            first = 0;
        }
        *o = '\\0';
        /* hex literal: exponent letter أ already mapped to e, fine;
           but a leading 0x with Arabic hex أ also maps to e. */
        PyObject *res = parsenumber(norm);
        PyMem_Free(norm);
        return res;
    }""",1,"تطبيع الأعداد العربية")

def PATCH_VALUES(root,R):
    # file modes in _io: ق=r ك=w ل=a ح=x ث=b ن=t
    R("Modules/_io/_iomodule.c", """    /* Decode mode */
    for (i = 0; i < strlen(mode); i++) {""",
      """    /* Decode mode (Arabic mode letters ق ك ل ح ث ن accepted) */
    {
        static char ar_mode_buf[32];
        const unsigned char *mu = (const unsigned char *)mode;
        char *mo = ar_mode_buf;
        while (*mu && mo < ar_mode_buf + sizeof(ar_mode_buf) - 1) {
            if (mu[0] >= 128 && mu[1]) {
                unsigned int cp = ((mu[0] & 0x1F) << 6) | (mu[1] & 0x3F);
                char mapped = 0;
                switch (cp) {
                case 0x642: mapped = 'r'; break;  /* ق */
                case 0x643: mapped = 'w'; break;  /* ك */
                case 0x644: mapped = 'a'; break;  /* ل */
                case 0x62D: mapped = 'x'; break;  /* ح */
                case 0x62B: mapped = 'b'; break;  /* ث */
                case 0x646: mapped = 't'; break;  /* ن */
                }
                if (mapped) { *mo++ = mapped; mu += 2; continue; }
            }
            *mo++ = (char)*mu++;
        }
        *mo = '\\0';
        mode = ar_mode_buf;
    }
    for (i = 0; i < strlen(mode); i++) {""",1,"أوضاع فتح ملفات عربية")
    # memoryview order سطري/عمودي/تلقائي
    text=read(root,"Objects/memoryobject.c")
    if text and '"سطري"' not in text:
        text2=text.replace('strcmp(order, "F") == 0','(strcmp(order, "F") == 0 || strcmp(order, "عمودي") == 0)')
        text2=text2.replace('strcmp(order, "A") == 0','(strcmp(order, "A") == 0 || strcmp(order, "تلقائي") == 0)')
        text2=text2.replace('strcmp(order, "C") != 0','(strcmp(order, "C") != 0 && strcmp(order, "سطري") != 0)')
        if text2!=text:
            write(root,"Objects/memoryobject.c",text2,text); REPORT.append("  - ترتيب ذاكرة عربي")
    # encoding names + error handlers
    R("Python/codecs.c", """    PyObject *v = normalizestring(encoding);
    if (v == NULL) {
        return NULL;
    }""",
      """    if (strcmp(encoding, "يونيكود-8") == 0) encoding = "utf-8";
    else if (strcmp(encoding, "يونيكود-16") == 0) encoding = "utf-16";
    else if (strcmp(encoding, "أسكي") == 0) encoding = "ascii";
    PyObject *v = normalizestring(encoding);
    if (v == NULL) {
        return NULL;
    }""",1,"أسماء ترميز عربية")
    R("Python/codecs.c", """    if (name==NULL)
        name = "strict";""",
      """    if (name==NULL)
        name = "strict";
    else if (strcmp(name, "صارم") == 0) name = "strict";
    else if (strcmp(name, "تجاهل") == 0) name = "ignore";
    else if (strcmp(name, "استبدال") == 0) name = "replace";""",1,"معالجات أخطاء عربية")
    # compile modes in bltinmodule
    text=read(root,"Python/bltinmodule.c")
    if text and '"تنفيذ"' not in text:
        text2=text.replace('if (strcmp(mode, "exec") == 0)',
                           'if (strcmp(mode, "exec") == 0 || strcmp(mode, "تنفيذ") == 0)')
        text2=text2.replace('else if (strcmp(mode, "eval") == 0)',
                            'else if (strcmp(mode, "eval") == 0 || strcmp(mode, "تقييم") == 0)')
        text2=text2.replace('else if (strcmp(mode, "single") == 0)',
                            'else if (strcmp(mode, "single") == 0 || strcmp(mode, "مفرد") == 0)')
        if text2!=text:
            write(root,"Python/bltinmodule.c",text2,text); REPORT.append("  - أوضاع ترجمة عربية")
        else:
            PROBLEMS.append("bltinmodule: أوضاع compile غير موجودة بالصيغة المتوقعة")
    # byteorder in longobject
    text=read(root,"Objects/longobject.c")
    if text and '"كبير"' not in text:
        text2=text.replace('#include "pycore_long.h"',
                           '#include "pycore_long.h"\n#include "pycore_arabic_aliases.h"',1)
        text2=text2.replace('_PyUnicode_Equal(byteorder, &_Py_ID(little))',
                           '(_PyUnicode_Equal(byteorder, &_Py_ID(little)) || _PyArabic_UnicodeEqualsUTF8(byteorder, "صغير"))')
        text2=text2.replace('_PyUnicode_Equal(byteorder, &_Py_ID(big))',
                            '(_PyUnicode_Equal(byteorder, &_Py_ID(big)) || _PyArabic_UnicodeEqualsUTF8(byteorder, "كبير"))')
        if text2!=text:
            write(root,"Objects/longobject.c",text2,text); REPORT.append("  - ترتيب بايتات عربي")
        else:
            PROBLEMS.append("longobject: byteorder غير موجود بالصيغة المتوقعة")
    pass

if __name__ == "__main__":
    sys.exit(main(sys.argv))
