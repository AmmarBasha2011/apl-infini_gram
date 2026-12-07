"""مولّد تلقائياً — مكتبة infini_gram لـ APL.

مكتبة infini_gram للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية infini_gram، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

INFINI_GRAM_FUNCS = {
    "ينفيني_جرام_كب_ينجين_اتريبوتيون_دوك": "infini_gram.cpp_engine.AttributionDoc",
    "ينفيني_جرام_كب_ينجين_اتريبوتيون_سبان": "infini_gram.cpp_engine.AttributionSpan",
    "ينفيني_جرام_كب_ينجين_اتريبوتيون_نتيجة": "infini_gram.cpp_engine.AttributionResult",
    "ينفيني_جرام_كب_ينجين_بروب_نتيجة": "infini_gram.cpp_engine.ProbResult",
    "ينفيني_جرام_كب_ينجين_جد_كنف_نتيجة": "infini_gram.cpp_engine.FindCnfResult",
    "ينفيني_جرام_كب_ينجين_جد_نتيجة": "infini_gram.cpp_engine.FindResult",
    "ينفيني_جرام_كب_ينجين_داتاستور_شارد": "infini_gram.cpp_engine.DatastoreShard",
    "ينفيني_جرام_كب_ينجين_دوك_نتيجة_U16": "infini_gram.cpp_engine.DocResult_U16",
    "ينفيني_جرام_كب_ينجين_دوك_نتيجة_U32": "infini_gram.cpp_engine.DocResult_U32",
    "ينفيني_جرام_كب_ينجين_دوك_نتيجة_U8": "infini_gram.cpp_engine.DocResult_U8",
    "ينفيني_جرام_كب_ينجين_ديست_توكين_نتيجة": "infini_gram.cpp_engine.DistTokenResult",
    "ينفيني_جرام_كب_ينجين_ديست_نتيجة_U16": "infini_gram.cpp_engine.DistResult_U16",
    "ينفيني_جرام_كب_ينجين_ديست_نتيجة_U32": "infini_gram.cpp_engine.DistResult_U32",
    "ينفيني_جرام_كب_ينجين_ديست_نتيجة_U8": "infini_gram.cpp_engine.DistResult_U8",
    "ينفيني_جرام_كب_ينجين_سيرتش_دوكس_نتيجة_U16": "infini_gram.cpp_engine.SearchDocsResult_U16",
    "ينفيني_جرام_كب_ينجين_سيرتش_دوكس_نتيجة_U32": "infini_gram.cpp_engine.SearchDocsResult_U32",
    "ينفيني_جرام_كب_ينجين_سيرتش_دوكس_نتيجة_U8": "infini_gram.cpp_engine.SearchDocsResult_U8",
    "ينفيني_جرام_كب_ينجين_عدد_نتيجة": "infini_gram.cpp_engine.CountResult",
    "ينفيني_جرام_كب_ينجين_كريتيفيتي_نتيجة": "infini_gram.cpp_engine.CreativityResult",
    "ينفيني_جرام_كب_ينجين_ينجين_U16": "infini_gram.cpp_engine.Engine_U16",
    "ينفيني_جرام_كب_ينجين_ينجين_U16_اتريبوت": "infini_gram.cpp_engine.Engine_U16.attribute",
    "ينفيني_جرام_كب_ينجين_ينجين_U16_بروب": "infini_gram.cpp_engine.Engine_U16.prob",
    "ينفيني_جرام_كب_ينجين_ينجين_U16_جد": "infini_gram.cpp_engine.Engine_U16.find",
    "ينفيني_جرام_كب_ينجين_ينجين_U16_جد_كنف": "infini_gram.cpp_engine.Engine_U16.find_cnf",
    "ينفيني_جرام_كب_ينجين_ينجين_U16_جلب_إجمالي_دوك_كنت": "infini_gram.cpp_engine.Engine_U16.get_total_doc_cnt",
    "ينفيني_جرام_كب_ينجين_ينجين_U16_جلب_توك_كنت": "infini_gram.cpp_engine.Engine_U16.get_tok_cnt",
    "ينفيني_جرام_كب_ينجين_ينجين_U16_جلب_جديد_شاردس_حسب_فهرس_دير": "infini_gram.cpp_engine.Engine_U16.get_new_shards_by_index_dir",
    "ينفيني_جرام_كب_ينجين_ينجين_U16_جلب_دس_حجم": "infini_gram.cpp_engine.Engine_U16.get_ds_size",
    "ينفيني_جرام_كب_ينجين_ينجين_U16_جلب_دوك_حسب_بتر": "infini_gram.cpp_engine.Engine_U16.get_doc_by_ptr",
    "ينفيني_جرام_كب_ينجين_ينجين_U16_جلب_دوك_حسب_بتر_2": "infini_gram.cpp_engine.Engine_U16.get_doc_by_ptr_2",
    "ينفيني_جرام_كب_ينجين_ينجين_U16_جلب_دوك_حسب_رانك": "infini_gram.cpp_engine.Engine_U16.get_doc_by_rank",
    "ينفيني_جرام_كب_ينجين_ينجين_U16_جلب_دوك_حسب_رانك_2": "infini_gram.cpp_engine.Engine_U16.get_doc_by_rank_2",
    "ينفيني_جرام_كب_ينجين_ينجين_U16_جلب_دوك_حسب_يكس": "infini_gram.cpp_engine.Engine_U16.get_doc_by_ix",
    "ينفيني_جرام_كب_ينجين_ينجين_U16_جلب_دوك_حسب_يكس_2": "infini_gram.cpp_engine.Engine_U16.get_doc_by_ix_2",
    "ينفيني_جرام_كب_ينجين_ينجين_U16_جلب_دوكس_حسب_بترس": "infini_gram.cpp_engine.Engine_U16.get_docs_by_ptrs",
    "ينفيني_جرام_كب_ينجين_ينجين_U16_جلب_دوكس_حسب_بترس_2": "infini_gram.cpp_engine.Engine_U16.get_docs_by_ptrs_2",
    "ينفيني_جرام_كب_ينجين_ينجين_U16_جلب_دوكس_حسب_رانكس": "infini_gram.cpp_engine.Engine_U16.get_docs_by_ranks",
    "ينفيني_جرام_كب_ينجين_ينجين_U16_جلب_دوكس_حسب_رانكس_2": "infini_gram.cpp_engine.Engine_U16.get_docs_by_ranks_2",
    "ينفيني_جرام_كب_ينجين_ينجين_U16_جلب_دوكس_حسب_يكس": "infini_gram.cpp_engine.Engine_U16.get_docs_by_ixs",
    "ينفيني_جرام_كب_ينجين_ينجين_U16_جلب_دوكس_حسب_يكس_2": "infini_gram.cpp_engine.Engine_U16.get_docs_by_ixs_2",
    "ينفيني_جرام_كب_ينجين_ينجين_U16_جلب_نوم_شاردس": "infini_gram.cpp_engine.Engine_U16.get_num_shards",
    "ينفيني_جرام_كب_ينجين_ينجين_U16_سيرتش_دوكس": "infini_gram.cpp_engine.Engine_U16.search_docs",
    "ينفيني_جرام_كب_ينجين_ينجين_U16_سيرتش_دوكس_كنف": "infini_gram.cpp_engine.Engine_U16.search_docs_cnf",
    "ينفيني_جرام_كب_ينجين_ينجين_U16_عدد": "infini_gram.cpp_engine.Engine_U16.count",
    "ينفيني_جرام_كب_ينجين_ينجين_U16_عدد_كنف": "infini_gram.cpp_engine.Engine_U16.count_cnf",
    "ينفيني_جرام_كب_ينجين_ينجين_U16_كريتيفيتي": "infini_gram.cpp_engine.Engine_U16.creativity",
    "ينفيني_جرام_كب_ينجين_ينجين_U16_كومبوت_ونيجرام_كاونتس": "infini_gram.cpp_engine.Engine_U16.compute_unigram_counts",
    "ينفيني_جرام_كب_ينجين_ينجين_U16_نتد": "infini_gram.cpp_engine.Engine_U16.ntd",
    "ينفيني_جرام_كب_ينجين_ينجين_U16_ينفجرام_بروب": "infini_gram.cpp_engine.Engine_U16.infgram_prob",
    "ينفيني_جرام_كب_ينجين_ينجين_U16_ينفجرام_نتد": "infini_gram.cpp_engine.Engine_U16.infgram_ntd",
    "ينفيني_جرام_كب_ينجين_ينجين_U32": "infini_gram.cpp_engine.Engine_U32",
    "ينفيني_جرام_كب_ينجين_ينجين_U32_اتريبوت": "infini_gram.cpp_engine.Engine_U32.attribute",
    "ينفيني_جرام_كب_ينجين_ينجين_U32_بروب": "infini_gram.cpp_engine.Engine_U32.prob",
    "ينفيني_جرام_كب_ينجين_ينجين_U32_جد": "infini_gram.cpp_engine.Engine_U32.find",
    "ينفيني_جرام_كب_ينجين_ينجين_U32_جد_كنف": "infini_gram.cpp_engine.Engine_U32.find_cnf",
    "ينفيني_جرام_كب_ينجين_ينجين_U32_جلب_إجمالي_دوك_كنت": "infini_gram.cpp_engine.Engine_U32.get_total_doc_cnt",
    "ينفيني_جرام_كب_ينجين_ينجين_U32_جلب_توك_كنت": "infini_gram.cpp_engine.Engine_U32.get_tok_cnt",
    "ينفيني_جرام_كب_ينجين_ينجين_U32_جلب_جديد_شاردس_حسب_فهرس_دير": "infini_gram.cpp_engine.Engine_U32.get_new_shards_by_index_dir",
    "ينفيني_جرام_كب_ينجين_ينجين_U32_جلب_دس_حجم": "infini_gram.cpp_engine.Engine_U32.get_ds_size",
    "ينفيني_جرام_كب_ينجين_ينجين_U32_جلب_دوك_حسب_بتر": "infini_gram.cpp_engine.Engine_U32.get_doc_by_ptr",
    "ينفيني_جرام_كب_ينجين_ينجين_U32_جلب_دوك_حسب_بتر_2": "infini_gram.cpp_engine.Engine_U32.get_doc_by_ptr_2",
    "ينفيني_جرام_كب_ينجين_ينجين_U32_جلب_دوك_حسب_رانك": "infini_gram.cpp_engine.Engine_U32.get_doc_by_rank",
    "ينفيني_جرام_كب_ينجين_ينجين_U32_جلب_دوك_حسب_رانك_2": "infini_gram.cpp_engine.Engine_U32.get_doc_by_rank_2",
    "ينفيني_جرام_كب_ينجين_ينجين_U32_جلب_دوك_حسب_يكس": "infini_gram.cpp_engine.Engine_U32.get_doc_by_ix",
    "ينفيني_جرام_كب_ينجين_ينجين_U32_جلب_دوك_حسب_يكس_2": "infini_gram.cpp_engine.Engine_U32.get_doc_by_ix_2",
    "ينفيني_جرام_كب_ينجين_ينجين_U32_جلب_دوكس_حسب_بترس": "infini_gram.cpp_engine.Engine_U32.get_docs_by_ptrs",
    "ينفيني_جرام_كب_ينجين_ينجين_U32_جلب_دوكس_حسب_بترس_2": "infini_gram.cpp_engine.Engine_U32.get_docs_by_ptrs_2",
    "ينفيني_جرام_كب_ينجين_ينجين_U32_جلب_دوكس_حسب_رانكس": "infini_gram.cpp_engine.Engine_U32.get_docs_by_ranks",
    "ينفيني_جرام_كب_ينجين_ينجين_U32_جلب_دوكس_حسب_رانكس_2": "infini_gram.cpp_engine.Engine_U32.get_docs_by_ranks_2",
    "ينفيني_جرام_كب_ينجين_ينجين_U32_جلب_دوكس_حسب_يكس": "infini_gram.cpp_engine.Engine_U32.get_docs_by_ixs",
    "ينفيني_جرام_كب_ينجين_ينجين_U32_جلب_دوكس_حسب_يكس_2": "infini_gram.cpp_engine.Engine_U32.get_docs_by_ixs_2",
    "ينفيني_جرام_كب_ينجين_ينجين_U32_جلب_نوم_شاردس": "infini_gram.cpp_engine.Engine_U32.get_num_shards",
    "ينفيني_جرام_كب_ينجين_ينجين_U32_سيرتش_دوكس": "infini_gram.cpp_engine.Engine_U32.search_docs",
    "ينفيني_جرام_كب_ينجين_ينجين_U32_سيرتش_دوكس_كنف": "infini_gram.cpp_engine.Engine_U32.search_docs_cnf",
    "ينفيني_جرام_كب_ينجين_ينجين_U32_عدد": "infini_gram.cpp_engine.Engine_U32.count",
    "ينفيني_جرام_كب_ينجين_ينجين_U32_عدد_كنف": "infini_gram.cpp_engine.Engine_U32.count_cnf",
    "ينفيني_جرام_كب_ينجين_ينجين_U32_كريتيفيتي": "infini_gram.cpp_engine.Engine_U32.creativity",
    "ينفيني_جرام_كب_ينجين_ينجين_U32_كومبوت_ونيجرام_كاونتس": "infini_gram.cpp_engine.Engine_U32.compute_unigram_counts",
    "ينفيني_جرام_كب_ينجين_ينجين_U32_نتد": "infini_gram.cpp_engine.Engine_U32.ntd",
    "ينفيني_جرام_كب_ينجين_ينجين_U32_ينفجرام_بروب": "infini_gram.cpp_engine.Engine_U32.infgram_prob",
    "ينفيني_جرام_كب_ينجين_ينجين_U32_ينفجرام_نتد": "infini_gram.cpp_engine.Engine_U32.infgram_ntd",
    "ينفيني_جرام_كب_ينجين_ينجين_U8": "infini_gram.cpp_engine.Engine_U8",
    "ينفيني_جرام_كب_ينجين_ينجين_U8_اتريبوت": "infini_gram.cpp_engine.Engine_U8.attribute",
    "ينفيني_جرام_كب_ينجين_ينجين_U8_بروب": "infini_gram.cpp_engine.Engine_U8.prob",
    "ينفيني_جرام_كب_ينجين_ينجين_U8_جد": "infini_gram.cpp_engine.Engine_U8.find",
    "ينفيني_جرام_كب_ينجين_ينجين_U8_جد_كنف": "infini_gram.cpp_engine.Engine_U8.find_cnf",
    "ينفيني_جرام_كب_ينجين_ينجين_U8_جلب_إجمالي_دوك_كنت": "infini_gram.cpp_engine.Engine_U8.get_total_doc_cnt",
    "ينفيني_جرام_كب_ينجين_ينجين_U8_جلب_توك_كنت": "infini_gram.cpp_engine.Engine_U8.get_tok_cnt",
    "ينفيني_جرام_كب_ينجين_ينجين_U8_جلب_جديد_شاردس_حسب_فهرس_دير": "infini_gram.cpp_engine.Engine_U8.get_new_shards_by_index_dir",
    "ينفيني_جرام_كب_ينجين_ينجين_U8_جلب_دس_حجم": "infini_gram.cpp_engine.Engine_U8.get_ds_size",
    "ينفيني_جرام_كب_ينجين_ينجين_U8_جلب_دوك_حسب_بتر": "infini_gram.cpp_engine.Engine_U8.get_doc_by_ptr",
    "ينفيني_جرام_كب_ينجين_ينجين_U8_جلب_دوك_حسب_بتر_2": "infini_gram.cpp_engine.Engine_U8.get_doc_by_ptr_2",
    "ينفيني_جرام_كب_ينجين_ينجين_U8_جلب_دوك_حسب_رانك": "infini_gram.cpp_engine.Engine_U8.get_doc_by_rank",
    "ينفيني_جرام_كب_ينجين_ينجين_U8_جلب_دوك_حسب_رانك_2": "infini_gram.cpp_engine.Engine_U8.get_doc_by_rank_2",
    "ينفيني_جرام_كب_ينجين_ينجين_U8_جلب_دوك_حسب_يكس": "infini_gram.cpp_engine.Engine_U8.get_doc_by_ix",
    "ينفيني_جرام_كب_ينجين_ينجين_U8_جلب_دوك_حسب_يكس_2": "infini_gram.cpp_engine.Engine_U8.get_doc_by_ix_2",
    "ينفيني_جرام_كب_ينجين_ينجين_U8_جلب_دوكس_حسب_بترس": "infini_gram.cpp_engine.Engine_U8.get_docs_by_ptrs",
    "ينفيني_جرام_كب_ينجين_ينجين_U8_جلب_دوكس_حسب_بترس_2": "infini_gram.cpp_engine.Engine_U8.get_docs_by_ptrs_2",
    "ينفيني_جرام_كب_ينجين_ينجين_U8_جلب_دوكس_حسب_رانكس": "infini_gram.cpp_engine.Engine_U8.get_docs_by_ranks",
    "ينفيني_جرام_كب_ينجين_ينجين_U8_جلب_دوكس_حسب_رانكس_2": "infini_gram.cpp_engine.Engine_U8.get_docs_by_ranks_2",
    "ينفيني_جرام_كب_ينجين_ينجين_U8_جلب_دوكس_حسب_يكس": "infini_gram.cpp_engine.Engine_U8.get_docs_by_ixs",
    "ينفيني_جرام_كب_ينجين_ينجين_U8_جلب_دوكس_حسب_يكس_2": "infini_gram.cpp_engine.Engine_U8.get_docs_by_ixs_2",
    "ينفيني_جرام_كب_ينجين_ينجين_U8_جلب_نوم_شاردس": "infini_gram.cpp_engine.Engine_U8.get_num_shards",
    "ينفيني_جرام_كب_ينجين_ينجين_U8_سيرتش_دوكس": "infini_gram.cpp_engine.Engine_U8.search_docs",
    "ينفيني_جرام_كب_ينجين_ينجين_U8_سيرتش_دوكس_كنف": "infini_gram.cpp_engine.Engine_U8.search_docs_cnf",
    "ينفيني_جرام_كب_ينجين_ينجين_U8_عدد": "infini_gram.cpp_engine.Engine_U8.count",
    "ينفيني_جرام_كب_ينجين_ينجين_U8_عدد_كنف": "infini_gram.cpp_engine.Engine_U8.count_cnf",
    "ينفيني_جرام_كب_ينجين_ينجين_U8_كريتيفيتي": "infini_gram.cpp_engine.Engine_U8.creativity",
    "ينفيني_جرام_كب_ينجين_ينجين_U8_كومبوت_ونيجرام_كاونتس": "infini_gram.cpp_engine.Engine_U8.compute_unigram_counts",
    "ينفيني_جرام_كب_ينجين_ينجين_U8_نتد": "infini_gram.cpp_engine.Engine_U8.ntd",
    "ينفيني_جرام_كب_ينجين_ينجين_U8_ينفجرام_بروب": "infini_gram.cpp_engine.Engine_U8.infgram_prob",
    "ينفيني_جرام_كب_ينجين_ينجين_U8_ينفجرام_نتد": "infini_gram.cpp_engine.Engine_U8.infgram_ntd",
    "ينفيني_جرام_كب_ينجين_ينجين_ديف_U16": "infini_gram.cpp_engine.EngineDiff_U16",
    "ينفيني_جرام_كب_ينجين_ينجين_ديف_U16_جلب_دوكس_حسب_بترس_2_مجمّع": "infini_gram.cpp_engine.EngineDiff_U16.get_docs_by_ptrs_2_grouped",
    "ينفيني_جرام_كب_ينجين_ينجين_ديف_U32": "infini_gram.cpp_engine.EngineDiff_U32",
    "ينفيني_جرام_كب_ينجين_ينجين_ديف_U32_جلب_دوكس_حسب_بترس_2_مجمّع": "infini_gram.cpp_engine.EngineDiff_U32.get_docs_by_ptrs_2_grouped",
    "ينفيني_جرام_كب_ينجين_ينجين_ديف_U8": "infini_gram.cpp_engine.EngineDiff_U8",
    "ينفيني_جرام_كب_ينجين_ينجين_ديف_U8_جلب_دوكس_حسب_بترس_2_مجمّع": "infini_gram.cpp_engine.EngineDiff_U8.get_docs_by_ptrs_2_grouped",
    "ينفيني_جرام_كب_ينجين_ينفجرام_بروب_نتيجة": "infini_gram.cpp_engine.InfgramProbResult",
    "ينفيني_جرام_كب_ينجين_ينفجرام_ديست_نتيجة_U16": "infini_gram.cpp_engine.InfgramDistResult_U16",
    "ينفيني_جرام_كب_ينجين_ينفجرام_ديست_نتيجة_U32": "infini_gram.cpp_engine.InfgramDistResult_U32",
    "ينفيني_جرام_كب_ينجين_ينفجرام_ديست_نتيجة_U8": "infini_gram.cpp_engine.InfgramDistResult_U8",
    "ينفيني_جرام_موديلس_اتريبوتيون_دوك": "infini_gram.models.AttributionDoc",
    "ينفيني_جرام_موديلس_اتريبوتيون_ريسبونس": "infini_gram.models.AttributionResponse",
    "ينفيني_جرام_موديلس_اتريبوتيون_سبان": "infini_gram.models.AttributionSpan",
    "ينفيني_جرام_موديلس_بروب_ريسبونس": "infini_gram.models.ProbResponse",
    "ينفيني_جرام_موديلس_جد_ريسبونس": "infini_gram.models.FindResponse",
    "ينفيني_جرام_موديلس_جد_كنف_ريسبونس": "infini_gram.models.FindCnfResponse",
    "ينفيني_جرام_موديلس_جلب_دوكس_حسب_بترس_ريكويست_ويث_تاكيدون": "infini_gram.models.GetDocsByPtrsRequestWithTakedown",
    "ينفيني_جرام_موديلس_خطأ_ريسبونس": "infini_gram.models.ErrorResponse",
    "ينفيني_جرام_موديلس_دوك_نتيجة": "infini_gram.models.DocResult",
    "ينفيني_جرام_موديلس_ديست_توكين_نتيجة": "infini_gram.models.DistTokenResult",
    "ينفيني_جرام_موديلس_سيرتش_دوكس_ريسبونس": "infini_gram.models.SearchDocsResponse",
    "ينفيني_جرام_موديلس_عدد_ريسبونس": "infini_gram.models.CountResponse",
    "ينفيني_جرام_موديلس_كريتيفيتي_ريسبونس": "infini_gram.models.CreativityResponse",
    "ينفيني_جرام_موديلس_نتد_ريسبونس": "infini_gram.models.NtdResponse",
    "ينفيني_جرام_موديلس_ينف_جرام_بروب_ريسبونس": "infini_gram.models.InfGramProbResponse",
    "ينفيني_جرام_موديلس_ينف_جرام_نتد_ريسبونس": "infini_gram.models.InfGramNtdResponse",
    "ينفيني_جرام_ينجين_ينفيني_جرام_ينجين": "infini_gram.engine.InfiniGramEngine",
    "ينفيني_جرام_ينجين_ينفيني_جرام_ينجين_اتريبوت": "infini_gram.engine.InfiniGramEngine.attribute",
    "ينفيني_جرام_ينجين_ينفيني_جرام_ينجين_بروب": "infini_gram.engine.InfiniGramEngine.prob",
    "ينفيني_جرام_ينجين_ينفيني_جرام_ينجين_تشيك_كنف": "infini_gram.engine.InfiniGramEngine.check_cnf",
    "ينفيني_جرام_ينجين_ينفيني_جرام_ينجين_تشيك_كويري_يدس": "infini_gram.engine.InfiniGramEngine.check_query_ids",
    "ينفيني_جرام_ينجين_ينفيني_جرام_ينجين_جد": "infini_gram.engine.InfiniGramEngine.find",
    "ينفيني_جرام_ينجين_ينفيني_جرام_ينجين_جد_كنف": "infini_gram.engine.InfiniGramEngine.find_cnf",
    "ينفيني_جرام_ينجين_ينفيني_جرام_ينجين_جلب_إجمالي_دوك_كنت": "infini_gram.engine.InfiniGramEngine.get_total_doc_cnt",
    "ينفيني_جرام_ينجين_ينفيني_جرام_ينجين_جلب_جديد_شاردس_حسب_فهرس_دير": "infini_gram.engine.InfiniGramEngine.get_new_shards_by_index_dir",
    "ينفيني_جرام_ينجين_ينفيني_جرام_ينجين_جلب_دوك_حسب_بتر": "infini_gram.engine.InfiniGramEngine.get_doc_by_ptr",
    "ينفيني_جرام_ينجين_ينفيني_جرام_ينجين_جلب_دوك_حسب_بتر_2": "infini_gram.engine.InfiniGramEngine.get_doc_by_ptr_2",
    "ينفيني_جرام_ينجين_ينفيني_جرام_ينجين_جلب_دوك_حسب_رانك": "infini_gram.engine.InfiniGramEngine.get_doc_by_rank",
    "ينفيني_جرام_ينجين_ينفيني_جرام_ينجين_جلب_دوك_حسب_رانك_2": "infini_gram.engine.InfiniGramEngine.get_doc_by_rank_2",
    "ينفيني_جرام_ينجين_ينفيني_جرام_ينجين_جلب_دوك_حسب_يكس": "infini_gram.engine.InfiniGramEngine.get_doc_by_ix",
    "ينفيني_جرام_ينجين_ينفيني_جرام_ينجين_جلب_دوك_حسب_يكس_2": "infini_gram.engine.InfiniGramEngine.get_doc_by_ix_2",
    "ينفيني_جرام_ينجين_ينفيني_جرام_ينجين_جلب_دوكس_حسب_بترس": "infini_gram.engine.InfiniGramEngine.get_docs_by_ptrs",
    "ينفيني_جرام_ينجين_ينفيني_جرام_ينجين_جلب_دوكس_حسب_بترس_2": "infini_gram.engine.InfiniGramEngine.get_docs_by_ptrs_2",
    "ينفيني_جرام_ينجين_ينفيني_جرام_ينجين_جلب_دوكس_حسب_رانكس": "infini_gram.engine.InfiniGramEngine.get_docs_by_ranks",
    "ينفيني_جرام_ينجين_ينفيني_جرام_ينجين_جلب_دوكس_حسب_رانكس_2": "infini_gram.engine.InfiniGramEngine.get_docs_by_ranks_2",
    "ينفيني_جرام_ينجين_ينفيني_جرام_ينجين_جلب_دوكس_حسب_يكس": "infini_gram.engine.InfiniGramEngine.get_docs_by_ixs",
    "ينفيني_جرام_ينجين_ينفيني_جرام_ينجين_جلب_دوكس_حسب_يكس_2": "infini_gram.engine.InfiniGramEngine.get_docs_by_ixs_2",
    "ينفيني_جرام_ينجين_ينفيني_جرام_ينجين_ديف": "infini_gram.engine.InfiniGramEngineDiff",
    "ينفيني_جرام_ينجين_ينفيني_جرام_ينجين_ديف_جلب_دوكس_حسب_بترس_2_مجمّع": "infini_gram.engine.InfiniGramEngineDiff.get_docs_by_ptrs_2_grouped",
    "ينفيني_جرام_ينجين_ينفيني_جرام_ينجين_سيرتش_دوكس": "infini_gram.engine.InfiniGramEngine.search_docs",
    "ينفيني_جرام_ينجين_ينفيني_جرام_ينجين_سيرتش_دوكس_كنف": "infini_gram.engine.InfiniGramEngine.search_docs_cnf",
    "ينفيني_جرام_ينجين_ينفيني_جرام_ينجين_عدد": "infini_gram.engine.InfiniGramEngine.count",
    "ينفيني_جرام_ينجين_ينفيني_جرام_ينجين_عدد_كنف": "infini_gram.engine.InfiniGramEngine.count_cnf",
    "ينفيني_جرام_ينجين_ينفيني_جرام_ينجين_كريتيفيتي": "infini_gram.engine.InfiniGramEngine.creativity",
    "ينفيني_جرام_ينجين_ينفيني_جرام_ينجين_كومبوت_ونيجرام_كاونتس": "infini_gram.engine.InfiniGramEngine.compute_unigram_counts",
    "ينفيني_جرام_ينجين_ينفيني_جرام_ينجين_نتد": "infini_gram.engine.InfiniGramEngine.ntd",
    "ينفيني_جرام_ينجين_ينفيني_جرام_ينجين_ينفجرام_بروب": "infini_gram.engine.InfiniGramEngine.infgram_prob",
    "ينفيني_جرام_ينجين_ينفيني_جرام_ينجين_ينفجرام_نتد": "infini_gram.engine.InfiniGramEngine.infgram_ntd",
    "ينفيني_جرام_ينديكسينج_بويلد_سا": "infini_gram.indexing.build_sa",
    "ينفيني_جرام_ينديكسينج_توك": "infini_gram.indexing.tok",
    "ينفيني_جرام_ينديكسينج_توكينيز": "infini_gram.indexing.tokenize",
    "ينفيني_جرام_ينديكسينج_حمّل_ملف": "infini_gram.indexing.load_file",
    "ينفيني_جرام_ينديكسينج_مين": "infini_gram.indexing.main",
}

INFINI_GRAM_CONSTS = {
    "ينفيني_جرام_ينديكسينج_HACK": "infini_gram.indexing.HACK",
}

IMPORT_MODULES = ['infini_gram', 'infini_gram.cpp_engine', 'infini_gram.engine', 'infini_gram.indexing', 'infini_gram.models']
IMPORT_CHECK = r"(?<![\w.])(?:infini_gram)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

INFINI_GRAM_HELP = [
    "# infini_gram - مكتبة infini_gram للغة APL",
]

_INFINI_GRAM_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _infini_gram_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in INFINI_GRAM_CONSTS:
        return INFINI_GRAM_CONSTS[word]
    if word in INFINI_GRAM_FUNCS:
        return INFINI_GRAM_FUNCS[word] + (open_paren or "")
    return match.group(0)


def INFINI_GRAM_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _INFINI_GRAM_TOKEN.sub(_infini_gram_replace, text)
