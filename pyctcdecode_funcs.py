"""مولّد تلقائياً — مكتبة pyctcdecode لـ APL.

مكتبة pyctcdecode للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pyctcdecode، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYCTCDECODE_FUNCS = {
    "بيكتكديكود_الفابيت_الفابيت": "pyctcdecode.alphabet.Alphabet",
    "بيكتكديكود_الفابيت_الفابيت_بويلد_الفابيت": "pyctcdecode.alphabet.Alphabet.build_alphabet",
    "بيكتكديكود_الفابيت_الفابيت_دومبس": "pyctcdecode.alphabet.Alphabet.dumps",
    "بيكتكديكود_الفابيت_الفابيت_لودس": "pyctcdecode.alphabet.Alphabet.loads",
    "بيكتكديكود_الفابيت_فيريفي_الفابيت_كوفيراج": "pyctcdecode.alphabet.verify_alphabet_coverage",
    "بيكتكديكود_ديكودير_بويلد_كتكديكودير": "pyctcdecode.decoder.build_ctcdecoder",
    "بيكتكديكود_ديكودير_بيم_سيرتش_ديكودير_CTC": "pyctcdecode.decoder.BeamSearchDecoderCTC",
    "بيكتكديكود_ديكودير_بيم_سيرتش_ديكودير_CTC_امسح_كلاس_موديلس": "pyctcdecode.decoder.BeamSearchDecoderCTC.clear_class_models",
    "بيكتكديكود_ديكودير_بيم_سيرتش_ديكودير_CTC_بارس_ديريكتوري_كونتينتس": "pyctcdecode.decoder.BeamSearchDecoderCTC.parse_directory_contents",
    "بيكتكديكود_ديكودير_بيم_سيرتش_ديكودير_CTC_حمّل_فروم_دير": "pyctcdecode.decoder.BeamSearchDecoderCTC.load_from_dir",
    "بيكتكديكود_ديكودير_بيم_سيرتش_ديكودير_CTC_حمّل_فروم_هف_هوب": "pyctcdecode.decoder.BeamSearchDecoderCTC.load_from_hf_hub",
    "بيكتكديكود_ديكودير_بيم_سيرتش_ديكودير_CTC_ديكود": "pyctcdecode.decoder.BeamSearchDecoderCTC.decode",
    "بيكتكديكود_ديكودير_بيم_سيرتش_ديكودير_CTC_ديكود_باتش": "pyctcdecode.decoder.BeamSearchDecoderCTC.decode_batch",
    "بيكتكديكود_ديكودير_بيم_سيرتش_ديكودير_CTC_ديكود_بيمس": "pyctcdecode.decoder.BeamSearchDecoderCTC.decode_beams",
    "بيكتكديكود_ديكودير_بيم_سيرتش_ديكودير_CTC_ديكود_بيمس_باتش": "pyctcdecode.decoder.BeamSearchDecoderCTC.decode_beams_batch",
    "بيكتكديكود_ديكودير_بيم_سيرتش_ديكودير_CTC_ريسيت_بارامس": "pyctcdecode.decoder.BeamSearchDecoderCTC.reset_params",
    "بيكتكديكود_ديكودير_بيم_سيرتش_ديكودير_CTC_ساف_إلى_دير": "pyctcdecode.decoder.BeamSearchDecoderCTC.save_to_dir",
    "بيكتكديكود_ديكودير_بيم_سيرتش_ديكودير_CTC_كلينوب": "pyctcdecode.decoder.BeamSearchDecoderCTC.cleanup",
    "بيكتكديكود_لانجواج_موديل_حمّل_ونيجرام_ضبط_فروم_اربا": "pyctcdecode.language_model.load_unigram_set_from_arpa",
    "بيكتكديكود_لانجواج_موديل_لانجواج_موديل": "pyctcdecode.language_model.LanguageModel",
    "بيكتكديكود_لانجواج_موديل_لانجواج_موديل_بارس_ديريكتوري_كونتينتس": "pyctcdecode.language_model.LanguageModel.parse_directory_contents",
    "بيكتكديكود_لانجواج_موديل_لانجواج_موديل_جلب_بدء_حالة": "pyctcdecode.language_model.LanguageModel.get_start_state",
    "بيكتكديكود_لانجواج_موديل_لانجواج_موديل_حمّل_فروم_دير": "pyctcdecode.language_model.LanguageModel.load_from_dir",
    "بيكتكديكود_لانجواج_موديل_لانجواج_موديل_ريسيت_بارامس": "pyctcdecode.language_model.LanguageModel.reset_params",
    "بيكتكديكود_لانجواج_موديل_لانجواج_موديل_ساف_إلى_دير": "pyctcdecode.language_model.LanguageModel.save_to_dir",
    "بيكتكديكود_لانجواج_موديل_لانجواج_موديل_سكور": "pyctcdecode.language_model.LanguageModel.score",
    "بيكتكديكود_لانجواج_موديل_لانجواج_موديل_سكور_بارتيال_توكين": "pyctcdecode.language_model.LanguageModel.score_partial_token",
    "بيكتكديكود_لانجواج_موديل_مجرد_لانجواج_موديل": "pyctcdecode.language_model.AbstractLanguageModel",
    "بيكتكديكود_لانجواج_موديل_مجرد_لانجواج_موديل_جلب_بدء_حالة": "pyctcdecode.language_model.AbstractLanguageModel.get_start_state",
    "بيكتكديكود_لانجواج_موديل_مجرد_لانجواج_موديل_حمّل_فروم_دير": "pyctcdecode.language_model.AbstractLanguageModel.load_from_dir",
    "بيكتكديكود_لانجواج_موديل_مجرد_لانجواج_موديل_ريسيت_بارامس": "pyctcdecode.language_model.AbstractLanguageModel.reset_params",
    "بيكتكديكود_لانجواج_موديل_مجرد_لانجواج_موديل_ساف_إلى_دير": "pyctcdecode.language_model.AbstractLanguageModel.save_to_dir",
    "بيكتكديكود_لانجواج_موديل_مجرد_لانجواج_موديل_سكور": "pyctcdecode.language_model.AbstractLanguageModel.score",
    "بيكتكديكود_لانجواج_موديل_مجرد_لانجواج_موديل_سكور_بارتيال_توكين": "pyctcdecode.language_model.AbstractLanguageModel.score_partial_token",
    "بيكتكديكود_لانجواج_موديل_مولتي_لانجواج_موديل": "pyctcdecode.language_model.MultiLanguageModel",
    "بيكتكديكود_لانجواج_موديل_مولتي_لانجواج_موديل_جلب_بدء_حالة": "pyctcdecode.language_model.MultiLanguageModel.get_start_state",
    "بيكتكديكود_لانجواج_موديل_مولتي_لانجواج_موديل_سكور": "pyctcdecode.language_model.MultiLanguageModel.score",
    "بيكتكديكود_لانجواج_موديل_مولتي_لانجواج_موديل_سكور_بارتيال_توكين": "pyctcdecode.language_model.MultiLanguageModel.score_partial_token",
    "بيكتكديكود_لانجواج_موديل_هوتورد_سكورير": "pyctcdecode.language_model.HotwordScorer",
    "بيكتكديكود_لانجواج_موديل_هوتورد_سكورير_بويلد_سكورير": "pyctcdecode.language_model.HotwordScorer.build_scorer",
    "بيكتكديكود_لانجواج_موديل_هوتورد_سكورير_سكور": "pyctcdecode.language_model.HotwordScorer.score",
    "بيكتكديكود_لانجواج_موديل_هوتورد_سكورير_سكور_بارتيال_توكين": "pyctcdecode.language_model.HotwordScorer.score_partial_token",
}

PYCTCDECODE_CONSTS = {
    "بيكتكديكود_الفابيت_BPE_TOKEN": "pyctcdecode.alphabet.BPE_TOKEN",
    "بيكتكديكود_الفابيت_UNK_BPE_TOKEN": "pyctcdecode.alphabet.UNK_BPE_TOKEN",
    "بيكتكديكود_الفابيت_UNK_TOKEN": "pyctcdecode.alphabet.UNK_TOKEN",
    "بيكتكديكود_ديكودير_BPE_TOKEN": "pyctcdecode.decoder.BPE_TOKEN",
    "بيكتكديكود_ديكودير_MIN_TOKEN_CLIP_P": "pyctcdecode.decoder.MIN_TOKEN_CLIP_P",
    "بيكتكديكود_ديكودير_TYPE_تشيكينج": "pyctcdecode.decoder.TYPE_CHECKING",
    "بيكتكديكود_ديكودير_افتراضي_ALPHA": "pyctcdecode.decoder.DEFAULT_ALPHA",
    "بيكتكديكود_ديكودير_افتراضي_BEAM_WIDTH": "pyctcdecode.decoder.DEFAULT_BEAM_WIDTH",
    "بيكتكديكود_ديكودير_افتراضي_BETA": "pyctcdecode.decoder.DEFAULT_BETA",
    "بيكتكديكود_ديكودير_افتراضي_MIN_TOKEN_LOGP": "pyctcdecode.decoder.DEFAULT_MIN_TOKEN_LOGP",
    "بيكتكديكود_ديكودير_افتراضي_PRUNE_BEAMS": "pyctcdecode.decoder.DEFAULT_PRUNE_BEAMS",
    "بيكتكديكود_ديكودير_افتراضي_PRUNE_LOGP": "pyctcdecode.decoder.DEFAULT_PRUNE_LOGP",
    "بيكتكديكود_ديكودير_افتراضي_SCORE_LM_باونداري": "pyctcdecode.decoder.DEFAULT_SCORE_LM_BOUNDARY",
    "بيكتكديكود_ديكودير_افتراضي_UNK_LOGP_وفسيت": "pyctcdecode.decoder.DEFAULT_UNK_LOGP_OFFSET",
    "بيكتكديكود_ديكودير_افتراضي_هوتورد_ويغت": "pyctcdecode.decoder.DEFAULT_HOTWORD_WEIGHT",
    "بيكتكديكود_كونستانتس_AVG_TOKEN_LEN": "pyctcdecode.constants.AVG_TOKEN_LEN",
    "بيكتكديكود_كونستانتس_LOG_BASE_تشانج_عامل": "pyctcdecode.constants.LOG_BASE_CHANGE_FACTOR",
    "بيكتكديكود_كونستانتس_MIN_TOKEN_CLIP_P": "pyctcdecode.constants.MIN_TOKEN_CLIP_P",
    "بيكتكديكود_كونستانتس_افتراضي_ALPHA": "pyctcdecode.constants.DEFAULT_ALPHA",
    "بيكتكديكود_كونستانتس_افتراضي_BEAM_WIDTH": "pyctcdecode.constants.DEFAULT_BEAM_WIDTH",
    "بيكتكديكود_كونستانتس_افتراضي_BETA": "pyctcdecode.constants.DEFAULT_BETA",
    "بيكتكديكود_كونستانتس_افتراضي_MIN_TOKEN_LOGP": "pyctcdecode.constants.DEFAULT_MIN_TOKEN_LOGP",
    "بيكتكديكود_كونستانتس_افتراضي_PRUNE_BEAMS": "pyctcdecode.constants.DEFAULT_PRUNE_BEAMS",
    "بيكتكديكود_كونستانتس_افتراضي_PRUNE_LOGP": "pyctcdecode.constants.DEFAULT_PRUNE_LOGP",
    "بيكتكديكود_كونستانتس_افتراضي_SCORE_LM_باونداري": "pyctcdecode.constants.DEFAULT_SCORE_LM_BOUNDARY",
    "بيكتكديكود_كونستانتس_افتراضي_UNK_LOGP_وفسيت": "pyctcdecode.constants.DEFAULT_UNK_LOGP_OFFSET",
    "بيكتكديكود_كونستانتس_افتراضي_هوتورد_ويغت": "pyctcdecode.constants.DEFAULT_HOTWORD_WEIGHT",
    "بيكتكديكود_لانجواج_موديل_AVG_TOKEN_LEN": "pyctcdecode.language_model.AVG_TOKEN_LEN",
    "بيكتكديكود_لانجواج_موديل_LOG_BASE_تشانج_عامل": "pyctcdecode.language_model.LOG_BASE_CHANGE_FACTOR",
    "بيكتكديكود_لانجواج_موديل_افتراضي_ALPHA": "pyctcdecode.language_model.DEFAULT_ALPHA",
    "بيكتكديكود_لانجواج_موديل_افتراضي_BETA": "pyctcdecode.language_model.DEFAULT_BETA",
    "بيكتكديكود_لانجواج_موديل_افتراضي_SCORE_LM_باونداري": "pyctcdecode.language_model.DEFAULT_SCORE_LM_BOUNDARY",
    "بيكتكديكود_لانجواج_موديل_افتراضي_UNK_LOGP_وفسيت": "pyctcdecode.language_model.DEFAULT_UNK_LOGP_OFFSET",
    "بيكتكديكود_لانجواج_موديل_افتراضي_هوتورد_ويغت": "pyctcdecode.language_model.DEFAULT_HOTWORD_WEIGHT",
}

IMPORT_MODULES = ['pyctcdecode', 'pyctcdecode.alphabet', 'pyctcdecode.constants', 'pyctcdecode.decoder', 'pyctcdecode.language_model']
IMPORT_CHECK = r"(?<![\w.])(?:pyctcdecode)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYCTCDECODE_HELP = [
    "# pyctcdecode - مكتبة pyctcdecode للغة APL",
]

_PYCTCDECODE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pyctcdecode_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYCTCDECODE_CONSTS:
        return PYCTCDECODE_CONSTS[word]
    if word in PYCTCDECODE_FUNCS:
        return PYCTCDECODE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYCTCDECODE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYCTCDECODE_TOKEN.sub(_pyctcdecode_replace, text)
