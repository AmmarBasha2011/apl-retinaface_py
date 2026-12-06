# مكتبة retinaface_py للغة APL

مكتبة retinaface للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `retinaface`.

## التثبيت

```
عمار مكتبة تحميل retinaface_py
```

أو من داخل مشروعك:

```apl
استورد retinaface
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `retinaface`، فلازم تكون متسطبة:

```
pip install retinaface-py
```

## الكلمات اللي بتضيفها

**50 عنصراً عربياً** (الدوال: 49، الثوابت: 1).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `ريتينافاك_بيانات_بيانات_اوجمينت_بريبروك` | `retinaface.data.data_augment.preproc` | دالة |
| `ريتينافاك_بيانات_ويدير_فاك_ديتيكتيون_كولات` | `retinaface.data.wider_face.detection_collate` | دالة |
| `ريتينافاك_بيانات_ويدير_فاك_ويدير_فاك_ديتيكتيون` | `retinaface.data.wider_face.WiderFaceDetection` | دالة |
| `ريتينافاك_ديتيكت_احذف_بريفيكس` | `retinaface.detect.remove_prefix` | دالة |
| `ريتينافاك_ديتيكت_تشيك_مفاتيح` | `retinaface.detect.check_keys` | دالة |
| `ريتينافاك_ديتيكت_حمّل_موديل` | `retinaface.detect.load_model` | دالة |
| `ريتينافاك_ليرس_فونكتيونس_بريور_بوكس_بريور_بوكس` | `retinaface.layers.functions.prior_box.PriorBox` | دالة |
| `ريتينافاك_ليرس_فونكتيونس_بريور_بوكس_بريور_بوكس_فوروارد` | `retinaface.layers.functions.prior_box.PriorBox.forward` | دالة |
| `ريتينافاك_ليرس_مودوليس_مولتيبوكس_لوس_مولتي_بوكس_لوس` | `retinaface.layers.modules.multibox_loss.MultiBoxLoss` | دالة |
| `ريتينافاك_ليرس_مودوليس_مولتيبوكس_لوس_مولتي_بوكس_لوس_فوروارد` | `retinaface.layers.modules.multibox_loss.MultiBoxLoss.forward` | دالة |
| `ريتينافاك_موديلس_ريتينافاك_بوكس_رأس` | `retinaface.models.retinaface.BboxHead` | دالة |
| `ريتينافاك_موديلس_ريتينافاك_بوكس_رأس_فوروارد` | `retinaface.models.retinaface.BboxHead.forward` | دالة |
| `ريتينافاك_موديلس_ريتينافاك_ريتينا_فاك` | `retinaface.models.retinaface.RetinaFace` | دالة |
| `ريتينافاك_موديلس_ريتينافاك_ريتينا_فاك_فوروارد` | `retinaface.models.retinaface.RetinaFace.forward` | دالة |
| `ريتينافاك_موديلس_ريتينافاك_كلاس_رأس` | `retinaface.models.retinaface.ClassHead` | دالة |
| `ريتينافاك_موديلس_ريتينافاك_كلاس_رأس_فوروارد` | `retinaface.models.retinaface.ClassHead.forward` | دالة |
| `ريتينافاك_موديلس_ريتينافاك_لاندمارك_رأس` | `retinaface.models.retinaface.LandmarkHead` | دالة |
| `ريتينافاك_موديلس_ريتينافاك_لاندمارك_رأس_فوروارد` | `retinaface.models.retinaface.LandmarkHead.forward` | دالة |
| `ريتينافاك_موديلس_نيت_FPN` | `retinaface.models.net.FPN` | دالة |
| `ريتينافاك_موديلس_نيت_FPN_فوروارد` | `retinaface.models.net.FPN.forward` | دالة |
| `ريتينافاك_موديلس_نيت_SSH` | `retinaface.models.net.SSH` | دالة |
| `ريتينافاك_موديلس_نيت_SSH_فوروارد` | `retinaface.models.net.SSH.forward` | دالة |
| `ريتينافاك_موديلس_نيت_كونف_بن` | `retinaface.models.net.conv_bn` | دالة |
| `ريتينافاك_موديلس_نيت_كونف_بن_1_X_1` | `retinaface.models.net.conv_bn1X1` | دالة |
| `ريتينافاك_موديلس_نيت_كونف_بن_نو_ريلو` | `retinaface.models.net.conv_bn_no_relu` | دالة |
| `ريتينافاك_موديلس_نيت_كونف_دو` | `retinaface.models.net.conv_dw` | دالة |
| `ريتينافاك_موديلس_نيت_موبيل_نيت_V_1` | `retinaface.models.net.MobileNetV1` | دالة |
| `ريتينافاك_موديلس_نيت_موبيل_نيت_V_1_فوروارد` | `retinaface.models.net.MobileNetV1.forward` | دالة |
| `ريتينافاك_وتيلس_بوكس_وتيلس_بوينت_فورم` | `retinaface.utils.box_utils.point_form` | دالة |
| `ريتينافاك_وتيلس_بوكس_وتيلس_جاكارد` | `retinaface.utils.box_utils.jaccard` | دالة |
| `ريتينافاك_وتيلس_بوكس_وتيلس_ديكود` | `retinaface.utils.box_utils.decode` | دالة |
| `ريتينافاك_وتيلس_بوكس_وتيلس_ديكود_لاندم` | `retinaface.utils.box_utils.decode_landm` | دالة |
| `ريتينافاك_وتيلس_بوكس_وتيلس_سجل_مجموع_يكسب` | `retinaface.utils.box_utils.log_sum_exp` | دالة |
| `ريتينافاك_وتيلس_بوكس_وتيلس_سينتير_حجم` | `retinaface.utils.box_utils.center_size` | دالة |
| `ريتينافاك_وتيلس_بوكس_وتيلس_طابق` | `retinaface.utils.box_utils.match` | دالة |
| `ريتينافاك_وتيلس_بوكس_وتيلس_ماتريكس_ياو` | `retinaface.utils.box_utils.matrix_iou` | دالة |
| `ريتينافاك_وتيلس_بوكس_وتيلس_ماتريكس_يوف` | `retinaface.utils.box_utils.matrix_iof` | دالة |
| `ريتينافاك_وتيلس_بوكس_وتيلس_نمس` | `retinaface.utils.box_utils.nms` | دالة |
| `ريتينافاك_وتيلس_بوكس_وتيلس_ينتيرسيكت` | `retinaface.utils.box_utils.intersect` | دالة |
| `ريتينافاك_وتيلس_بوكس_وتيلس_ينكود` | `retinaface.utils.box_utils.encode` | دالة |
| `ريتينافاك_وتيلس_بوكس_وتيلس_ينكود_لاندم` | `retinaface.utils.box_utils.encode_landm` | دالة |
| `ريتينافاك_وتيلس_تيمير_تيمير` | `retinaface.utils.timer.Timer` | دالة |
| `ريتينافاك_وتيلس_تيمير_تيمير_امسح` | `retinaface.utils.timer.Timer.clear` | دالة |
| `ريتينافاك_وتيلس_تيمير_تيمير_توك` | `retinaface.utils.timer.Timer.toc` | دالة |
| `ريتينافاك_وتيلس_تيمير_تيمير_تيك` | `retinaface.utils.timer.Timer.tic` | دالة |
| `ريتينافاك_وتيلس_نمس_بي_كبو_نمس_بي_كبو_نمس` | `retinaface.utils.nms.py_cpu_nms.py_cpu_nms` | دالة |
| `ريتينافاك_ينفيرينك_فراميورك_ريتينا_فاك_ديتيكتور` | `retinaface.inference_framework.RetinaFaceDetector` | دالة |
| `ريتينافاك_ينفيرينك_فراميورك_ريتينا_فاك_ديتيكتور_ضبط_ينبوت_شاب` | `retinaface.inference_framework.RetinaFaceDetector.set_input_shape` | دالة |
| `ريتينافاك_ينفيرينك_فراميورك_ريتينا_فاك_ديتيكتور_ينفيرينك` | `retinaface.inference_framework.RetinaFaceDetector.inference` | دالة |
| `ريتينافاك_ليرس_مودوليس_مولتيبوكس_لوس_GPU` | `retinaface.layers.modules.multibox_loss.GPU` | ثابت |
