"""مولّد تلقائياً — مكتبة pycmpltrtok لـ APL.

مكتبة pycmpltrtok للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية PyCmpltrtok، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYCMPLTRTOK_FUNCS = {
    "بي_كمبلترتوك_كومون_3_د_أضف_سفير": "PyCmpltrtok.common_3d.add_sphere",
    "بي_كمبلترتوك_كومون_3_د_جلب_شريحة_من_سبارس_كسيز": "PyCmpltrtok.common_3d.get_slice_of_sparse_xyz",
    "بي_كمبلترتوك_كومون_3_د_جلب_كسيز": "PyCmpltrtok.common_3d.get_xyz",
    "بي_كمبلترتوك_كومون_3_د_جلب_مقطع": "PyCmpltrtok.common_3d.get_chunk",
    "بي_كمبلترتوك_كومون_3_د_حد_ين_مدى": "PyCmpltrtok.common_3d.limit_in_range",
    "بي_كمبلترتوك_كومون_3_د_خذ_ترونك_حسب_سكال": "PyCmpltrtok.common_3d.take_trunk_by_scale",
    "بي_كمبلترتوك_كومون_3_د_ريندير_أساس_بلانيس": "PyCmpltrtok.common_3d.render_base_planes",
    "بي_كمبلترتوك_كومون_3_د_ريندير_لاندمارك_فور_كسيز": "PyCmpltrtok.common_3d.render_landmark_for_xyz",
    "بي_كمبلترتوك_كومون_3_د_ف_2_س": "PyCmpltrtok.common_3d.f2s",
    "بي_كمبلترتوك_كومون_3_د_ف_2_سد": "PyCmpltrtok.common_3d.f2sd",
    "بي_كمبلترتوك_كومون_3_د_ف_2_شريحة": "PyCmpltrtok.common_3d.f2slice",
    "بي_كمبلترتوك_كومون_3_د_ف_2_ن": "PyCmpltrtok.common_3d.f2n",
    "بي_كمبلترتوك_كومون_3_د_فاليدات_شريحة_نس": "PyCmpltrtok.common_3d.validate_slice_ns",
    "بي_كمبلترتوك_كومون_3_د_فيت_021": "PyCmpltrtok.common_3d.fit_021",
    "بي_كمبلترتوك_كومون_3_د_ن_2_ف": "PyCmpltrtok.common_3d.n2f",
    "بي_كمبلترتوك_كومون_إلى_ديكود": "PyCmpltrtok.common.to_decode",
    "بي_كمبلترتوك_كومون_إلى_صحيح": "PyCmpltrtok.common.to_int",
    "بي_كمبلترتوك_كومون_احذف_ذيل_نيولين": "PyCmpltrtok.common.remove_tail_newline",
    "بي_كمبلترتوك_كومون_اكسيليرات_اك_بروسيس_بيانات": "PyCmpltrtok.common_accelerate.acc_process_data",
    "بي_كمبلترتوك_كومون_اكسيليرات_اك_فيت": "PyCmpltrtok.common_accelerate.acc_fit",
    "بي_كمبلترتوك_كومون_اكسيليرات_اك_كومبيل": "PyCmpltrtok.common_accelerate.acc_compile",
    "بي_كمبلترتوك_كومون_اكسيليرات_اك_يفالوات": "PyCmpltrtok.common_accelerate.acc_evaluate",
    "بي_كمبلترتوك_كومون_اوديو_كومبوس_واف_هيدير": "PyCmpltrtok.common_audio.compose_wav_header",
    "بي_كمبلترتوك_كومون_بارس_يدس_قائمة": "PyCmpltrtok.common.parse_ids_list",
    "بي_كمبلترتوك_كومون_بريفيكس": "PyCmpltrtok.common.prefix",
    "بي_كمبلترتوك_كومون_برينت_سجل": "PyCmpltrtok.common.print_log",
    "بي_كمبلترتوك_كومون_بيانات_ستروك_ابلي_ينديكسيس": "PyCmpltrtok.common_data_struc.apply_indexes",
    "بي_كمبلترتوك_كومون_بيمونجو_اقرأ_طبّق": "PyCmpltrtok.common_pymongo.read_map",
    "بي_كمبلترتوك_كومون_بيمونجو_بيمونجو_قاموس": "PyCmpltrtok.common_pymongo.PymongoDict",
    "بي_كمبلترتوك_كومون_بيمونجو_ساف_طبّق": "PyCmpltrtok.common_pymongo.save_map",
    "بي_كمبلترتوك_كومون_ترانسلات_س": "PyCmpltrtok.common.translate_s",
    "بي_كمبلترتوك_كومون_ترانسلات_نس": "PyCmpltrtok.common.translate_ns",
    "بي_كمبلترتوك_كومون_تشيك_نب": "PyCmpltrtok.common.check_np",
    "بي_كمبلترتوك_كومون_تشيك_نب_ديتيليد": "PyCmpltrtok.common.check_np_detailed",
    "بي_كمبلترتوك_كومون_تشيك_ينف": "PyCmpltrtok.common.check_env",
    "بي_كمبلترتوك_كومون_تورتش_باتشيفي_فاست": "PyCmpltrtok.common_torch.patchify_fast",
    "بي_كمبلترتوك_كومون_تورتش_تشيك_دتيب": "PyCmpltrtok.common_torch.check_dtype",
    "بي_كمبلترتوك_كومون_تورتش_تورتش_اك_توب_1": "PyCmpltrtok.common_torch.torch_acc_top1",
    "بي_كمبلترتوك_كومون_تورتش_تورتش_اك_توب_2": "PyCmpltrtok.common_torch.torch_acc_top2",
    "بي_كمبلترتوك_كومون_تورتش_تورتش_اك_توبن": "PyCmpltrtok.common_torch.torch_acc_topn",
    "بي_كمبلترتوك_كومون_تورتش_تورتش_بروسيس_بيانات": "PyCmpltrtok.common_torch.torch_process_data",
    "بي_كمبلترتوك_كومون_تورتش_تورتش_فيت": "PyCmpltrtok.common_torch.torch_fit",
    "بي_كمبلترتوك_كومون_تورتش_تورتش_كومبيل": "PyCmpltrtok.common_torch.torch_compile",
    "بي_كمبلترتوك_كومون_تورتش_تورتش_يفالوات": "PyCmpltrtok.common_torch.torch_evaluate",
    "بي_كمبلترتوك_كومون_تورتش_تورتش_ينفير": "PyCmpltrtok.common_torch.torch_infer",
    "بي_كمبلترتوك_كومون_تورتش_كومون_تورتش_استثناء": "PyCmpltrtok.common_torch.CommonTorchException",
    "بي_كمبلترتوك_كومون_تورن_وف_بروكسي": "PyCmpltrtok.common.turn_off_proxy",
    "بي_كمبلترتوك_كومون_تيدي_ار_فروم_ف_ريدلينيس": "PyCmpltrtok.common.tidy_arr_from_f_readlines",
    "بي_كمبلترتوك_كومون_جبجبو_برينت_جبو_وتيليزاتيون": "PyCmpltrtok.common_gpgpu.print_gpu_utilization",
    "بي_كمبلترتوك_كومون_جبجبو_جلب_جبو_ينديكسيس_فروم_ينف": "PyCmpltrtok.common_gpgpu.get_gpu_indexes_from_env",
    "بي_كمبلترتوك_كومون_جد_نول_بيت": "PyCmpltrtok.common.find_null_byte",
    "بي_كمبلترتوك_كومون_جلب_بروكسي": "PyCmpltrtok.common.get_proxy",
    "بي_كمبلترتوك_كومون_جلب_بريفيكس_فروم_مسار": "PyCmpltrtok.common.get_prefix_from_path",
    "بي_كمبلترتوك_كومون_جلب_تمب_ملف_اسم": "PyCmpltrtok.common.get_tmp_file_name",
    "بي_كمبلترتوك_كومون_جلب_دير_اسم_يكست": "PyCmpltrtok.common.get_dir_name_ext",
    "بي_كمبلترتوك_كومون_جلب_مسار_فروم_بريفيكس": "PyCmpltrtok.common.get_path_from_prefix",
    "بي_كمبلترتوك_كومون_جلب_نو_نص": "PyCmpltrtok.common.get_now_string",
    "بي_كمبلترتوك_كومون_جلب_نو_نص_شورت": "PyCmpltrtok.common.get_now_string_short",
    "بي_كمبلترتوك_كومون_جلوب_دير": "PyCmpltrtok.common.glob_dir",
    "بي_كمبلترتوك_كومون_دل_2_لد": "PyCmpltrtok.common.dl2ld",
    "بي_كمبلترتوك_كومون_ديفيد_صحيح": "PyCmpltrtok.common.divide_int",
    "بي_كمبلترتوك_كومون_ديكود_ضبط": "PyCmpltrtok.common.decode_set",
    "بي_كمبلترتوك_كومون_راند_اسم_عند_نو": "PyCmpltrtok.common.rand_name_on_now",
    "بي_كمبلترتوك_كومون_راند_باليت": "PyCmpltrtok.common.rand_palette",
    "بي_كمبلترتوك_كومون_راند_كولور": "PyCmpltrtok.common.rand_color",
    "بي_كمبلترتوك_كومون_ريديس_إلى_ريديس": "PyCmpltrtok.common_redis.toRedis",
    "بي_كمبلترتوك_كومون_ريديس_إلى_ريديس_ند": "PyCmpltrtok.common_redis.toRedisNd",
    "بي_كمبلترتوك_كومون_ريديس_إلى_ريديس_ند_لج": "PyCmpltrtok.common_redis.toRedisNdLg",
    "بي_كمبلترتوك_كومون_ريديس_فروم_ريديس": "PyCmpltrtok.common_redis.fromRedis",
    "بي_كمبلترتوك_كومون_ريديس_فروم_ريديس_ند": "PyCmpltrtok.common_redis.fromRedisNd",
    "بي_كمبلترتوك_كومون_ريديس_فروم_ريديس_ند_لج": "PyCmpltrtok.common_redis.fromRedisNdLg",
    "بي_كمبلترتوك_كومون_سوفيكس": "PyCmpltrtok.common.suffix",
    "بي_كمبلترتوك_كومون_سيب": "PyCmpltrtok.common.sep",
    "بي_كمبلترتوك_كومون_سيب_نص": "PyCmpltrtok.common.sep_str",
    "بي_كمبلترتوك_كومون_شرينك_ونديرسكور": "PyCmpltrtok.common.shrink_underscore",
    "بي_كمبلترتوك_كومون_صحيح_راوند": "PyCmpltrtok.common.int_round",
    "بي_كمبلترتوك_كومون_صحيح_سيل": "PyCmpltrtok.common.int_ceil",
    "بي_كمبلترتوك_كومون_صحيح_فلور": "PyCmpltrtok.common.int_floor",
    "بي_كمبلترتوك_كومون_ضبط_بروكسي": "PyCmpltrtok.common.set_proxy",
    "بي_كمبلترتوك_كومون_فرق_2_ميلي": "PyCmpltrtok.common.delta2milli",
    "بي_كمبلترتوك_كومون_فيسواليز_فيسواليز_كف_بيانات": "PyCmpltrtok.common_visualize.visualize_cv_data",
    "بي_كمبلترتوك_كومون_قائمة_2_نص_ويث_حد": "PyCmpltrtok.common.list2str_with_limit",
    "بي_كمبلترتوك_كومون_كلون": "PyCmpltrtok.common.clone",
    "بي_كمبلترتوك_كومون_لد_2_دل": "PyCmpltrtok.common.ld2dl",
    "بي_كمبلترتوك_كومون_لونج_نص_إلى_بلوك": "PyCmpltrtok.common.long_text_to_block",
    "بي_كمبلترتوك_كومون_مد_5": "PyCmpltrtok.common.md5",
    "بي_كمبلترتوك_كومون_ملف_وبس_تشانج_ملف_نمط": "PyCmpltrtok.common_file_ops.change_file_mode",
    "بي_كمبلترتوك_كومون_ملف_وبس_جلب_ملف_نمط": "PyCmpltrtok.common_file_ops.get_file_mode",
    "بي_كمبلترتوك_كومون_ملف_وبس_ينتيربريت_ملف_نمط": "PyCmpltrtok.common_file_ops.interpret_file_mode",
    "بي_كمبلترتوك_كومون_مي_تيمير": "PyCmpltrtok.common.MyTimer",
    "بي_كمبلترتوك_كومون_نب_شوفل": "PyCmpltrtok.common_np.shuffle",
    "بي_كمبلترتوك_كومون_نب_نورماليز": "PyCmpltrtok.common_np.normalize",
    "بي_كمبلترتوك_كومون_نب_نورماليز_واحد": "PyCmpltrtok.common_np.normalize_one",
    "بي_كمبلترتوك_كومون_نب_ونيهوت_حسب_لوت": "PyCmpltrtok.common_np.onehot_by_lut",
    "بي_كمبلترتوك_كومون_نب_وينت_8_إلى_فلت_حسب_لوت": "PyCmpltrtok.common_np.uint8_to_flt_by_lut",
    "بي_كمبلترتوك_كومون_هل_بريفيكس": "PyCmpltrtok.common.is_prefix",
    "بي_كمبلترتوك_كومون_هل_ديبوج_نمط": "PyCmpltrtok.common.is_debug_mode",
    "بي_كمبلترتوك_كومون_هل_سوفيكس": "PyCmpltrtok.common.is_suffix",
    "بي_كمبلترتوك_كومون_وبينكف_مي_حشو": "PyCmpltrtok.common_opencv.my_pad",
    "بي_كمبلترتوك_كومون_وبينكف_يمزوم_2_فيت_ريكت": "PyCmpltrtok.common_opencv.imzoom2fit_rect",
    "بي_كمبلترتوك_كومون_ويد": "PyCmpltrtok.common.uuid",
    "بي_كمبلترتوك_كومون_يملك_كونتينت": "PyCmpltrtok.common.has_content",
    "بي_كمبلترتوك_كومون_ينسور_ديكود_من_نص": "PyCmpltrtok.common.ensure_decode_of_str",
    "بي_كمبلترتوك_كومون_ينسور_فيلينام": "PyCmpltrtok.common.ensure_filename",
    "بي_كمبلترتوك_كومون_ينكود_ضبط": "PyCmpltrtok.common.encode_set",
    "بي_كمبلترتوك_وتيل_مونجو_احذف_كثير_حسب_وسير": "PyCmpltrtok.util_mongo.delete_many_by_user",
    "بي_كمبلترتوك_وتيل_مونجو_جلب_مرتب_حسب_مفتاح": "PyCmpltrtok.util_mongo.get_sorted_by_key",
    "بي_كمبلترتوك_وتيل_مونجو_جلب_هيستوري": "PyCmpltrtok.util_mongo.get_history",
    "بي_كمبلترتوك_وتيل_مونجو_ديكويوي": "PyCmpltrtok.util_mongo.dequeue",
    "بي_كمبلترتوك_وتيل_مونجو_سيتوب_ينديكسيس": "PyCmpltrtok.util_mongo.setup_indexes",
    "بي_كمبلترتوك_وتيل_مونجو_مونجو_جلب": "PyCmpltrtok.util_mongo.mongo_get",
    "بي_كمبلترتوك_وتيل_مونجو_مونجو_وبسيرت": "PyCmpltrtok.util_mongo.mongo_upsert",
    "بي_كمبلترتوك_وتيل_مونجو_ميرج_ديالوج_ين_اند_اوت": "PyCmpltrtok.util_mongo.merge_dialog_in_and_out",
    "بي_كمبلترتوك_وتيل_مونجو_ينكويوي": "PyCmpltrtok.util_mongo.enqueue",
}

PYCMPLTRTOK_CONSTS = {
    "بي_كمبلترتوك_كومون_اوديو_WAV_هيدير_LEN": "PyCmpltrtok.common_audio.WAV_HEADER_LEN",
    "بي_كمبلترتوك_كومون_بيمونجو_MAP_INDEX_NAME": "PyCmpltrtok.common_pymongo.MAP_INDEX_NAME",
    "بي_كمبلترتوك_وتيل_مونجو_ID": "PyCmpltrtok.util_mongo.ID",
    "بي_كمبلترتوك_وتيل_مونجو_KEY": "PyCmpltrtok.util_mongo.KEY",
    "بي_كمبلترتوك_وتيل_مونجو_USER": "PyCmpltrtok.util_mongo.USER",
    "بي_كمبلترتوك_وتيل_مونجو_VALUE": "PyCmpltrtok.util_mongo.VALUE",
    "بي_كمبلترتوك_وتيل_مونجو_مونجودب_NAME": "PyCmpltrtok.util_mongo.MONGODB_NAME",
}

IMPORT_MODULES = ['PyCmpltrtok', 'PyCmpltrtok.common', 'PyCmpltrtok.common_3d', 'PyCmpltrtok.common_accelerate', 'PyCmpltrtok.common_audio', 'PyCmpltrtok.common_data_struc', 'PyCmpltrtok.common_file_ops', 'PyCmpltrtok.common_gpgpu', 'PyCmpltrtok.common_np', 'PyCmpltrtok.common_opencv', 'PyCmpltrtok.common_pymongo', 'PyCmpltrtok.common_redis', 'PyCmpltrtok.common_torch', 'PyCmpltrtok.common_visualize', 'PyCmpltrtok.util_mongo']
IMPORT_CHECK = r"(?<![\w.])(?:PyCmpltrtok)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYCMPLTRTOK_HELP = [
    "# pycmpltrtok - مكتبة pycmpltrtok للغة APL",
]

_PYCMPLTRTOK_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pycmpltrtok_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYCMPLTRTOK_CONSTS:
        return PYCMPLTRTOK_CONSTS[word]
    if word in PYCMPLTRTOK_FUNCS:
        return PYCMPLTRTOK_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYCMPLTRTOK_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYCMPLTRTOK_TOKEN.sub(_pycmpltrtok_replace, text)
