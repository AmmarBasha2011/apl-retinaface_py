"""مولّد تلقائياً — مكتبة retinaface_py لـ APL.

مكتبة retinaface للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية retinaface، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

RETINAFACE_PY_FUNCS = {
    "ريتينافاك_بيانات_بيانات_اوجمينت_بريبروك": "retinaface.data.data_augment.preproc",
    "ريتينافاك_بيانات_ويدير_فاك_ديتيكتيون_كولات": "retinaface.data.wider_face.detection_collate",
    "ريتينافاك_بيانات_ويدير_فاك_ويدير_فاك_ديتيكتيون": "retinaface.data.wider_face.WiderFaceDetection",
    "ريتينافاك_ديتيكت_احذف_بريفيكس": "retinaface.detect.remove_prefix",
    "ريتينافاك_ديتيكت_تشيك_مفاتيح": "retinaface.detect.check_keys",
    "ريتينافاك_ديتيكت_حمّل_موديل": "retinaface.detect.load_model",
    "ريتينافاك_ليرس_فونكتيونس_بريور_بوكس_بريور_بوكس": "retinaface.layers.functions.prior_box.PriorBox",
    "ريتينافاك_ليرس_فونكتيونس_بريور_بوكس_بريور_بوكس_فوروارد": "retinaface.layers.functions.prior_box.PriorBox.forward",
    "ريتينافاك_ليرس_مودوليس_مولتيبوكس_لوس_مولتي_بوكس_لوس": "retinaface.layers.modules.multibox_loss.MultiBoxLoss",
    "ريتينافاك_ليرس_مودوليس_مولتيبوكس_لوس_مولتي_بوكس_لوس_فوروارد": "retinaface.layers.modules.multibox_loss.MultiBoxLoss.forward",
    "ريتينافاك_موديلس_ريتينافاك_بوكس_رأس": "retinaface.models.retinaface.BboxHead",
    "ريتينافاك_موديلس_ريتينافاك_بوكس_رأس_فوروارد": "retinaface.models.retinaface.BboxHead.forward",
    "ريتينافاك_موديلس_ريتينافاك_ريتينا_فاك": "retinaface.models.retinaface.RetinaFace",
    "ريتينافاك_موديلس_ريتينافاك_ريتينا_فاك_فوروارد": "retinaface.models.retinaface.RetinaFace.forward",
    "ريتينافاك_موديلس_ريتينافاك_كلاس_رأس": "retinaface.models.retinaface.ClassHead",
    "ريتينافاك_موديلس_ريتينافاك_كلاس_رأس_فوروارد": "retinaface.models.retinaface.ClassHead.forward",
    "ريتينافاك_موديلس_ريتينافاك_لاندمارك_رأس": "retinaface.models.retinaface.LandmarkHead",
    "ريتينافاك_موديلس_ريتينافاك_لاندمارك_رأس_فوروارد": "retinaface.models.retinaface.LandmarkHead.forward",
    "ريتينافاك_موديلس_نيت_FPN": "retinaface.models.net.FPN",
    "ريتينافاك_موديلس_نيت_FPN_فوروارد": "retinaface.models.net.FPN.forward",
    "ريتينافاك_موديلس_نيت_SSH": "retinaface.models.net.SSH",
    "ريتينافاك_موديلس_نيت_SSH_فوروارد": "retinaface.models.net.SSH.forward",
    "ريتينافاك_موديلس_نيت_كونف_بن": "retinaface.models.net.conv_bn",
    "ريتينافاك_موديلس_نيت_كونف_بن_1_X_1": "retinaface.models.net.conv_bn1X1",
    "ريتينافاك_موديلس_نيت_كونف_بن_نو_ريلو": "retinaface.models.net.conv_bn_no_relu",
    "ريتينافاك_موديلس_نيت_كونف_دو": "retinaface.models.net.conv_dw",
    "ريتينافاك_موديلس_نيت_موبيل_نيت_V_1": "retinaface.models.net.MobileNetV1",
    "ريتينافاك_موديلس_نيت_موبيل_نيت_V_1_فوروارد": "retinaface.models.net.MobileNetV1.forward",
    "ريتينافاك_وتيلس_بوكس_وتيلس_بوينت_فورم": "retinaface.utils.box_utils.point_form",
    "ريتينافاك_وتيلس_بوكس_وتيلس_جاكارد": "retinaface.utils.box_utils.jaccard",
    "ريتينافاك_وتيلس_بوكس_وتيلس_ديكود": "retinaface.utils.box_utils.decode",
    "ريتينافاك_وتيلس_بوكس_وتيلس_ديكود_لاندم": "retinaface.utils.box_utils.decode_landm",
    "ريتينافاك_وتيلس_بوكس_وتيلس_سجل_مجموع_يكسب": "retinaface.utils.box_utils.log_sum_exp",
    "ريتينافاك_وتيلس_بوكس_وتيلس_سينتير_حجم": "retinaface.utils.box_utils.center_size",
    "ريتينافاك_وتيلس_بوكس_وتيلس_طابق": "retinaface.utils.box_utils.match",
    "ريتينافاك_وتيلس_بوكس_وتيلس_ماتريكس_ياو": "retinaface.utils.box_utils.matrix_iou",
    "ريتينافاك_وتيلس_بوكس_وتيلس_ماتريكس_يوف": "retinaface.utils.box_utils.matrix_iof",
    "ريتينافاك_وتيلس_بوكس_وتيلس_نمس": "retinaface.utils.box_utils.nms",
    "ريتينافاك_وتيلس_بوكس_وتيلس_ينتيرسيكت": "retinaface.utils.box_utils.intersect",
    "ريتينافاك_وتيلس_بوكس_وتيلس_ينكود": "retinaface.utils.box_utils.encode",
    "ريتينافاك_وتيلس_بوكس_وتيلس_ينكود_لاندم": "retinaface.utils.box_utils.encode_landm",
    "ريتينافاك_وتيلس_تيمير_تيمير": "retinaface.utils.timer.Timer",
    "ريتينافاك_وتيلس_تيمير_تيمير_امسح": "retinaface.utils.timer.Timer.clear",
    "ريتينافاك_وتيلس_تيمير_تيمير_توك": "retinaface.utils.timer.Timer.toc",
    "ريتينافاك_وتيلس_تيمير_تيمير_تيك": "retinaface.utils.timer.Timer.tic",
    "ريتينافاك_وتيلس_نمس_بي_كبو_نمس_بي_كبو_نمس": "retinaface.utils.nms.py_cpu_nms.py_cpu_nms",
    "ريتينافاك_ينفيرينك_فراميورك_ريتينا_فاك_ديتيكتور": "retinaface.inference_framework.RetinaFaceDetector",
    "ريتينافاك_ينفيرينك_فراميورك_ريتينا_فاك_ديتيكتور_ضبط_ينبوت_شاب": "retinaface.inference_framework.RetinaFaceDetector.set_input_shape",
    "ريتينافاك_ينفيرينك_فراميورك_ريتينا_فاك_ديتيكتور_ينفيرينك": "retinaface.inference_framework.RetinaFaceDetector.inference",
}

RETINAFACE_PY_CONSTS = {
    "ريتينافاك_ليرس_مودوليس_مولتيبوكس_لوس_GPU": "retinaface.layers.modules.multibox_loss.GPU",
}

IMPORT_MODULES = ['retinaface', 'retinaface.data.data_augment', 'retinaface.data.wider_face', 'retinaface.detect', 'retinaface.inference_framework', 'retinaface.layers.functions.prior_box', 'retinaface.layers.modules.multibox_loss', 'retinaface.models.net', 'retinaface.models.retinaface', 'retinaface.utils.box_utils', 'retinaface.utils.nms.py_cpu_nms', 'retinaface.utils.timer']
IMPORT_CHECK = r"(?<![\w.])(?:retinaface)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

RETINAFACE_PY_HELP = [
    "# retinaface_py - مكتبة retinaface للغة APL",
]

_RETINAFACE_PY_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _retinaface_py_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in RETINAFACE_PY_CONSTS:
        return RETINAFACE_PY_CONSTS[word]
    if word in RETINAFACE_PY_FUNCS:
        return RETINAFACE_PY_FUNCS[word] + (open_paren or "")
    return match.group(0)


def RETINAFACE_PY_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _RETINAFACE_PY_TOKEN.sub(_retinaface_py_replace, text)
