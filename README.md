# مكتبة pyctcdecode للغة APL

مكتبة pyctcdecode للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `pyctcdecode`.

## التثبيت

```
عمار مكتبة تحميل pyctcdecode
```

أو من داخل مشروعك:

```apl
استورد pyctcdecode
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `pyctcdecode`، فلازم تكون متسطبة:

```
pip install pyctcdecode
```

## الكلمات اللي بتضيفها

**76 عنصراً عربياً** (الدوال: 42، الثوابت: 34).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بيكتكديكود_الفابيت_الفابيت` | `pyctcdecode.alphabet.Alphabet` | دالة |
| `بيكتكديكود_الفابيت_الفابيت_بويلد_الفابيت` | `pyctcdecode.alphabet.Alphabet.build_alphabet` | دالة |
| `بيكتكديكود_الفابيت_الفابيت_دومبس` | `pyctcdecode.alphabet.Alphabet.dumps` | دالة |
| `بيكتكديكود_الفابيت_الفابيت_لودس` | `pyctcdecode.alphabet.Alphabet.loads` | دالة |
| `بيكتكديكود_الفابيت_فيريفي_الفابيت_كوفيراج` | `pyctcdecode.alphabet.verify_alphabet_coverage` | دالة |
| `بيكتكديكود_ديكودير_بويلد_كتكديكودير` | `pyctcdecode.decoder.build_ctcdecoder` | دالة |
| `بيكتكديكود_ديكودير_بيم_سيرتش_ديكودير_CTC` | `pyctcdecode.decoder.BeamSearchDecoderCTC` | دالة |
| `بيكتكديكود_ديكودير_بيم_سيرتش_ديكودير_CTC_امسح_كلاس_موديلس` | `pyctcdecode.decoder.BeamSearchDecoderCTC.clear_class_models` | دالة |
| `بيكتكديكود_ديكودير_بيم_سيرتش_ديكودير_CTC_بارس_ديريكتوري_كونتينتس` | `pyctcdecode.decoder.BeamSearchDecoderCTC.parse_directory_contents` | دالة |
| `بيكتكديكود_ديكودير_بيم_سيرتش_ديكودير_CTC_حمّل_فروم_دير` | `pyctcdecode.decoder.BeamSearchDecoderCTC.load_from_dir` | دالة |
| `بيكتكديكود_ديكودير_بيم_سيرتش_ديكودير_CTC_حمّل_فروم_هف_هوب` | `pyctcdecode.decoder.BeamSearchDecoderCTC.load_from_hf_hub` | دالة |
| `بيكتكديكود_ديكودير_بيم_سيرتش_ديكودير_CTC_ديكود` | `pyctcdecode.decoder.BeamSearchDecoderCTC.decode` | دالة |
| `بيكتكديكود_ديكودير_بيم_سيرتش_ديكودير_CTC_ديكود_باتش` | `pyctcdecode.decoder.BeamSearchDecoderCTC.decode_batch` | دالة |
| `بيكتكديكود_ديكودير_بيم_سيرتش_ديكودير_CTC_ديكود_بيمس` | `pyctcdecode.decoder.BeamSearchDecoderCTC.decode_beams` | دالة |
| `بيكتكديكود_ديكودير_بيم_سيرتش_ديكودير_CTC_ديكود_بيمس_باتش` | `pyctcdecode.decoder.BeamSearchDecoderCTC.decode_beams_batch` | دالة |
| `بيكتكديكود_ديكودير_بيم_سيرتش_ديكودير_CTC_ريسيت_بارامس` | `pyctcdecode.decoder.BeamSearchDecoderCTC.reset_params` | دالة |
| `بيكتكديكود_ديكودير_بيم_سيرتش_ديكودير_CTC_ساف_إلى_دير` | `pyctcdecode.decoder.BeamSearchDecoderCTC.save_to_dir` | دالة |
| `بيكتكديكود_ديكودير_بيم_سيرتش_ديكودير_CTC_كلينوب` | `pyctcdecode.decoder.BeamSearchDecoderCTC.cleanup` | دالة |
| `بيكتكديكود_لانجواج_موديل_حمّل_ونيجرام_ضبط_فروم_اربا` | `pyctcdecode.language_model.load_unigram_set_from_arpa` | دالة |
| `بيكتكديكود_لانجواج_موديل_لانجواج_موديل` | `pyctcdecode.language_model.LanguageModel` | دالة |
| `بيكتكديكود_لانجواج_موديل_لانجواج_موديل_بارس_ديريكتوري_كونتينتس` | `pyctcdecode.language_model.LanguageModel.parse_directory_contents` | دالة |
| `بيكتكديكود_لانجواج_موديل_لانجواج_موديل_جلب_بدء_حالة` | `pyctcdecode.language_model.LanguageModel.get_start_state` | دالة |
| `بيكتكديكود_لانجواج_موديل_لانجواج_موديل_حمّل_فروم_دير` | `pyctcdecode.language_model.LanguageModel.load_from_dir` | دالة |
| `بيكتكديكود_لانجواج_موديل_لانجواج_موديل_ريسيت_بارامس` | `pyctcdecode.language_model.LanguageModel.reset_params` | دالة |
| `بيكتكديكود_لانجواج_موديل_لانجواج_موديل_ساف_إلى_دير` | `pyctcdecode.language_model.LanguageModel.save_to_dir` | دالة |
| `بيكتكديكود_لانجواج_موديل_لانجواج_موديل_سكور` | `pyctcdecode.language_model.LanguageModel.score` | دالة |
| `بيكتكديكود_لانجواج_موديل_لانجواج_موديل_سكور_بارتيال_توكين` | `pyctcdecode.language_model.LanguageModel.score_partial_token` | دالة |
| `بيكتكديكود_لانجواج_موديل_مجرد_لانجواج_موديل` | `pyctcdecode.language_model.AbstractLanguageModel` | دالة |
| `بيكتكديكود_لانجواج_موديل_مجرد_لانجواج_موديل_جلب_بدء_حالة` | `pyctcdecode.language_model.AbstractLanguageModel.get_start_state` | دالة |
| `بيكتكديكود_لانجواج_موديل_مجرد_لانجواج_موديل_حمّل_فروم_دير` | `pyctcdecode.language_model.AbstractLanguageModel.load_from_dir` | دالة |
| `بيكتكديكود_لانجواج_موديل_مجرد_لانجواج_موديل_ريسيت_بارامس` | `pyctcdecode.language_model.AbstractLanguageModel.reset_params` | دالة |
| `بيكتكديكود_لانجواج_موديل_مجرد_لانجواج_موديل_ساف_إلى_دير` | `pyctcdecode.language_model.AbstractLanguageModel.save_to_dir` | دالة |
| `بيكتكديكود_لانجواج_موديل_مجرد_لانجواج_موديل_سكور` | `pyctcdecode.language_model.AbstractLanguageModel.score` | دالة |
| `بيكتكديكود_لانجواج_موديل_مجرد_لانجواج_موديل_سكور_بارتيال_توكين` | `pyctcdecode.language_model.AbstractLanguageModel.score_partial_token` | دالة |
| `بيكتكديكود_لانجواج_موديل_مولتي_لانجواج_موديل` | `pyctcdecode.language_model.MultiLanguageModel` | دالة |
| `بيكتكديكود_لانجواج_موديل_مولتي_لانجواج_موديل_جلب_بدء_حالة` | `pyctcdecode.language_model.MultiLanguageModel.get_start_state` | دالة |
| `بيكتكديكود_لانجواج_موديل_مولتي_لانجواج_موديل_سكور` | `pyctcdecode.language_model.MultiLanguageModel.score` | دالة |
| `بيكتكديكود_لانجواج_موديل_مولتي_لانجواج_موديل_سكور_بارتيال_توكين` | `pyctcdecode.language_model.MultiLanguageModel.score_partial_token` | دالة |
| `بيكتكديكود_لانجواج_موديل_هوتورد_سكورير` | `pyctcdecode.language_model.HotwordScorer` | دالة |
| `بيكتكديكود_لانجواج_موديل_هوتورد_سكورير_بويلد_سكورير` | `pyctcdecode.language_model.HotwordScorer.build_scorer` | دالة |
| `بيكتكديكود_لانجواج_موديل_هوتورد_سكورير_سكور` | `pyctcdecode.language_model.HotwordScorer.score` | دالة |
| `بيكتكديكود_لانجواج_موديل_هوتورد_سكورير_سكور_بارتيال_توكين` | `pyctcdecode.language_model.HotwordScorer.score_partial_token` | دالة |
| `بيكتكديكود_الفابيت_BPE_TOKEN` | `pyctcdecode.alphabet.BPE_TOKEN` | ثابت |
| `بيكتكديكود_الفابيت_UNK_BPE_TOKEN` | `pyctcdecode.alphabet.UNK_BPE_TOKEN` | ثابت |
| `بيكتكديكود_الفابيت_UNK_TOKEN` | `pyctcdecode.alphabet.UNK_TOKEN` | ثابت |
| `بيكتكديكود_ديكودير_BPE_TOKEN` | `pyctcdecode.decoder.BPE_TOKEN` | ثابت |
| `بيكتكديكود_ديكودير_MIN_TOKEN_CLIP_P` | `pyctcdecode.decoder.MIN_TOKEN_CLIP_P` | ثابت |
| `بيكتكديكود_ديكودير_TYPE_تشيكينج` | `pyctcdecode.decoder.TYPE_CHECKING` | ثابت |
| `بيكتكديكود_ديكودير_افتراضي_ALPHA` | `pyctcdecode.decoder.DEFAULT_ALPHA` | ثابت |
| `بيكتكديكود_ديكودير_افتراضي_BEAM_WIDTH` | `pyctcdecode.decoder.DEFAULT_BEAM_WIDTH` | ثابت |
| `بيكتكديكود_ديكودير_افتراضي_BETA` | `pyctcdecode.decoder.DEFAULT_BETA` | ثابت |
| `بيكتكديكود_ديكودير_افتراضي_MIN_TOKEN_LOGP` | `pyctcdecode.decoder.DEFAULT_MIN_TOKEN_LOGP` | ثابت |
| `بيكتكديكود_ديكودير_افتراضي_PRUNE_BEAMS` | `pyctcdecode.decoder.DEFAULT_PRUNE_BEAMS` | ثابت |
| `بيكتكديكود_ديكودير_افتراضي_PRUNE_LOGP` | `pyctcdecode.decoder.DEFAULT_PRUNE_LOGP` | ثابت |
| `بيكتكديكود_ديكودير_افتراضي_SCORE_LM_باونداري` | `pyctcdecode.decoder.DEFAULT_SCORE_LM_BOUNDARY` | ثابت |
| `بيكتكديكود_ديكودير_افتراضي_UNK_LOGP_وفسيت` | `pyctcdecode.decoder.DEFAULT_UNK_LOGP_OFFSET` | ثابت |
| `بيكتكديكود_ديكودير_افتراضي_هوتورد_ويغت` | `pyctcdecode.decoder.DEFAULT_HOTWORD_WEIGHT` | ثابت |
| `بيكتكديكود_كونستانتس_AVG_TOKEN_LEN` | `pyctcdecode.constants.AVG_TOKEN_LEN` | ثابت |
| `بيكتكديكود_كونستانتس_LOG_BASE_تشانج_عامل` | `pyctcdecode.constants.LOG_BASE_CHANGE_FACTOR` | ثابت |
| `بيكتكديكود_كونستانتس_MIN_TOKEN_CLIP_P` | `pyctcdecode.constants.MIN_TOKEN_CLIP_P` | ثابت |
| `بيكتكديكود_كونستانتس_افتراضي_ALPHA` | `pyctcdecode.constants.DEFAULT_ALPHA` | ثابت |
| `بيكتكديكود_كونستانتس_افتراضي_BEAM_WIDTH` | `pyctcdecode.constants.DEFAULT_BEAM_WIDTH` | ثابت |
| `بيكتكديكود_كونستانتس_افتراضي_BETA` | `pyctcdecode.constants.DEFAULT_BETA` | ثابت |
| `بيكتكديكود_كونستانتس_افتراضي_MIN_TOKEN_LOGP` | `pyctcdecode.constants.DEFAULT_MIN_TOKEN_LOGP` | ثابت |
| `بيكتكديكود_كونستانتس_افتراضي_PRUNE_BEAMS` | `pyctcdecode.constants.DEFAULT_PRUNE_BEAMS` | ثابت |
| `بيكتكديكود_كونستانتس_افتراضي_PRUNE_LOGP` | `pyctcdecode.constants.DEFAULT_PRUNE_LOGP` | ثابت |
| `بيكتكديكود_كونستانتس_افتراضي_SCORE_LM_باونداري` | `pyctcdecode.constants.DEFAULT_SCORE_LM_BOUNDARY` | ثابت |
| `بيكتكديكود_كونستانتس_افتراضي_UNK_LOGP_وفسيت` | `pyctcdecode.constants.DEFAULT_UNK_LOGP_OFFSET` | ثابت |
| `بيكتكديكود_كونستانتس_افتراضي_هوتورد_ويغت` | `pyctcdecode.constants.DEFAULT_HOTWORD_WEIGHT` | ثابت |
| `بيكتكديكود_لانجواج_موديل_AVG_TOKEN_LEN` | `pyctcdecode.language_model.AVG_TOKEN_LEN` | ثابت |
| `بيكتكديكود_لانجواج_موديل_LOG_BASE_تشانج_عامل` | `pyctcdecode.language_model.LOG_BASE_CHANGE_FACTOR` | ثابت |
| `بيكتكديكود_لانجواج_موديل_افتراضي_ALPHA` | `pyctcdecode.language_model.DEFAULT_ALPHA` | ثابت |
| `بيكتكديكود_لانجواج_موديل_افتراضي_BETA` | `pyctcdecode.language_model.DEFAULT_BETA` | ثابت |
| `بيكتكديكود_لانجواج_موديل_افتراضي_SCORE_LM_باونداري` | `pyctcdecode.language_model.DEFAULT_SCORE_LM_BOUNDARY` | ثابت |
| `بيكتكديكود_لانجواج_موديل_افتراضي_UNK_LOGP_وفسيت` | `pyctcdecode.language_model.DEFAULT_UNK_LOGP_OFFSET` | ثابت |
| `بيكتكديكود_لانجواج_موديل_افتراضي_هوتورد_ويغت` | `pyctcdecode.language_model.DEFAULT_HOTWORD_WEIGHT` | ثابت |
