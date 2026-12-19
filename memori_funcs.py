"""مولّد تلقائياً — مكتبة memori لـ APL.

مكتبة memori للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية memori، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MEMORI_FUNCS = {
    "ميموري_اجينت_اجينت": "memori.agent.Agent",
    "ميموري_اجينت_اجينت_ريكال": "memori.agent.Agent.recall",
    "ميموري_اجينت_اجينت_ريكال_سوماري": "memori.agent.Agent.recall_summary",
    "ميموري_اجينت_اجينت_فيدباك": "memori.agent.Agent.feedback",
    "ميموري_اجينت_اجينت_كابتور_تورن": "memori.agent.Agent.capture_turn",
    "ميموري_اجينت_اجينت_كومباكتيون": "memori.agent.Agent.compaction",
    "ميموري_بروفيسيونينج_بروفيديرس_تيدب_زيرو_بارس_تيدب_زيرو_ريسبونس": "memori.provisioning.providers.tidb_zero.parse_tidb_zero_response",
    "ميموري_بروفيسيونينج_بروفيديرس_تيدب_زيرو_بروفيسيون_تيدب_زيرو": "memori.provisioning.providers.tidb_zero.provision_tidb_zero",
    "ميموري_بروفيسيونينج_بروفيسيون_ميموري": "memori.provisioning.provision_memori",
    "ميموري_بروفيسيونينج_جلب_بروفيسيون_نتيجة": "memori.provisioning.get_provision_result",
    "ميموري_لم_بيبيلينيس_بوست_ينفوك_فورمات_اوجمينتاتيون_ينبوت": "memori.llm.pipelines.post_invoke.format_augmentation_input",
    "ميموري_لم_بيبيلينيس_بوست_ينفوك_فورمات_بيلود": "memori.llm.pipelines.post_invoke.format_payload",
    "ميموري_لم_بيبيلينيس_بوست_ينفوك_هاندل_بوست_ريسبونس": "memori.llm.pipelines.post_invoke.handle_post_response",
    "ميموري_لم_بيبيلينيس_ريكال_ينجيكتيون_فورمات_ريكاليد_سوماري_أسطر": "memori.llm.pipelines.recall_injection.format_recalled_summary_lines",
    "ميموري_لم_بيبيلينيس_ريكال_ينجيكتيون_فورمات_ريكاليد_فاكت_أسطر": "memori.llm.pipelines.recall_injection.format_recalled_fact_lines",
    "ميموري_لم_بيبيلينيس_ريكال_ينجيكتيون_ينجيكت_ريكاليد_فاكتس": "memori.llm.pipelines.recall_injection.inject_recalled_facts",
    "ميموري_لم_بيبيلينيس_كونفيرساتيون_ينجيكتيون_ينجيكت_كونفيرساتيون_ميساجيس": "memori.llm.pipelines.conversation_injection.inject_conversation_messages",
    "ميموري_لم_ريجيستري": "memori.LlmRegistry",
    "ميموري_لم_ريجيستري_ريجيستير": "memori.LlmRegistry.register",
    "ميموري_لم_كلينتس_ديريكت_X_ي": "memori.llm.clients.direct.XAi",
    "ميموري_لم_كلينتس_ديريكت_X_ي_ريجيستير": "memori.llm.clients.direct.XAi.register",
    "ميموري_لم_كلينتس_ديريكت_افتح_ي": "memori.llm.clients.direct.OpenAi",
    "ميموري_لم_كلينتس_ديريكت_افتح_ي_ريجيستير": "memori.llm.clients.direct.OpenAi.register",
    "ميموري_لم_كلينتس_ديريكت_انثروبيك": "memori.llm.clients.direct.Anthropic",
    "ميموري_لم_كلينتس_ديريكت_انثروبيك_ريجيستير": "memori.llm.clients.direct.Anthropic.register",
    "ميموري_لم_كلينتس_ديريكت_بيدانتيك_ي": "memori.llm.clients.direct.PydanticAi",
    "ميموري_لم_كلينتس_ديريكت_بيدانتيك_ي_ريجيستير": "memori.llm.clients.direct.PydanticAi.register",
    "ميموري_لم_كلينتس_ديريكت_جوجل": "memori.llm.clients.direct.Google",
    "ميموري_لم_كلينتس_ديريكت_جوجل_ريجيستير": "memori.llm.clients.direct.Google.register",
    "ميموري_لم_كلينتس_ديريكت_ليت_LLM": "memori.llm.clients.direct.LiteLLM",
    "ميموري_لم_كلينتس_ديريكت_ليت_LLM_ريجيستير": "memori.llm.clients.direct.LiteLLM.register",
    "ميموري_لم_كلينتس_فراميوركس_اجنو": "memori.llm.clients.frameworks.Agno",
    "ميموري_لم_كلينتس_فراميوركس_اجنو_ريجيستير": "memori.llm.clients.frameworks.Agno.register",
    "ميموري_لم_كلينتس_فراميوركس_لانج_سلسلة": "memori.llm.clients.frameworks.LangChain",
    "ميموري_لم_كلينتس_فراميوركس_لانج_سلسلة_ريجيستير": "memori.llm.clients.frameworks.LangChain.register",
    "ميموري_لم_هيلبيرس_جوجل_سيستيم_ينستروكتيون_ألحق_إلى_جزء_وبج": "memori.llm.helpers.google_system_instruction.append_to_part_obj",
    "ميموري_لم_هيلبيرس_جوجل_سيستيم_ينستروكتيون_ألحق_إلى_جوجل_سيستيم_ينستروكتيون_قاموس": "memori.llm.helpers.google_system_instruction.append_to_google_system_instruction_dict",
    "ميموري_لم_هيلبيرس_جوجل_سيستيم_ينستروكتيون_ألحق_إلى_جوجل_سيستيم_ينستروكتيون_وبج": "memori.llm.helpers.google_system_instruction.append_to_google_system_instruction_obj",
    "ميموري_لم_هيلبيرس_جوجل_سيستيم_ينستروكتيون_ألحق_إلى_قائمة": "memori.llm.helpers.google_system_instruction.append_to_list",
    "ميموري_لم_هيلبيرس_جوجل_سيستيم_ينستروكتيون_ألحق_إلى_قائمة_وبج": "memori.llm.helpers.google_system_instruction.append_to_list_obj",
    "ميموري_لم_هيلبيرس_جوجل_سيستيم_ينستروكتيون_ألحق_إلى_كونتينت_قاموس": "memori.llm.helpers.google_system_instruction.append_to_content_dict",
    "ميموري_لم_هيلبيرس_جوجل_سيستيم_ينستروكتيون_ألحق_إلى_كونتينت_وبج": "memori.llm.helpers.google_system_instruction.append_to_content_obj",
    "ميموري_لم_هيلبيرس_جوجل_سيستيم_ينستروكتيون_ينجيكت_جوجل_سيستيم_ينستروكتيون": "memori.llm.helpers.google_system_instruction.inject_google_system_instruction",
    "ميموري_لم_هيلبيرس_سيرياليزاتيون_جلب_ريسبونس_كونتينت": "memori.llm.helpers.serialization.get_response_content",
    "ميموري_لم_هيلبيرس_سيرياليزاتيون_ساف_انسخ": "memori.llm.helpers.serialization.safe_copy",
    "ميموري_لم_هيلبيرس_سيرياليزاتيون_فورمات_ريسبونس": "memori.llm.helpers.serialization.format_response",
    "ميموري_لم_هيلبيرس_سيرياليزاتيون_فورمات_كوارجس": "memori.llm.helpers.serialization.format_kwargs",
    "ميموري_لم_هيلبيرس_سيرياليزاتيون_قاموس_إلى_جسون": "memori.llm.helpers.serialization.dict_to_json",
    "ميموري_لم_هيلبيرس_سيرياليزاتيون_كونفيرت_إلى_جسون": "memori.llm.helpers.serialization.convert_to_json",
    "ميموري_لم_هيلبيرس_سيرياليزاتيون_نص_وبجيكت_مابينج": "memori.llm.helpers.serialization.str_object_mapping",
    "ميموري_لم_هيلبيرس_كويري_يكستراكتيون_يكستراكت_فروم_كونتينتس": "memori.llm.helpers.query_extraction.extract_from_contents",
    "ميموري_لم_هيلبيرس_كويري_يكستراكتيون_يكستراكت_نص_فروم_أجزاء": "memori.llm.helpers.query_extraction.extract_text_from_parts",
    "ميموري_لم_هيلبيرس_كويري_يكستراكتيون_يكستراكت_وسير_كويري": "memori.llm.helpers.query_extraction.extract_user_query",
    "ميموري_لم_ينفوك_ستريمينج_ستريمينج_بودي": "memori.llm.invoke.streaming.StreamingBody",
    "ميموري_لم_ينفوك_ستريمينج_ستريمينج_بودي_اقرأ": "memori.llm.invoke.streaming.StreamingBody.read",
    "ميموري_لم_ينفوك_ستريمينج_ستريمينج_بودي_كونفيجور_ريكويست": "memori.llm.invoke.streaming.StreamingBody.configure_request",
    "ميموري_لم_ينفوك_ستريمينج_ستريمينج_بودي_كونفيجور_ينفوك": "memori.llm.invoke.streaming.StreamingBody.configure_invoke",
    "ميموري_لم_ينفوك_مكرر_اسينك_مكرر": "memori.llm.invoke.iterator.AsyncIterator",
    "ميموري_لم_ينفوك_مكرر_مكرر": "memori.llm.invoke.iterator.Iterator",
    "ميموري_لم_ينفوك_يتيرابل_يتيرابل": "memori.llm.invoke.iterable.Iterable",
    "ميموري_لم_ينفوك_يتيرابل_يتيرابل_كونفيجور_ريكويست": "memori.llm.invoke.iterable.Iterable.configure_request",
    "ميموري_لم_ينفوك_يتيرابل_يتيرابل_كونفيجور_ينفوك": "memori.llm.invoke.iterable.Iterable.configure_invoke",
    "ميموري_لم_ينفوك_ينفوك_ينفوك": "memori.llm.invoke.invoke.Invoke",
    "ميموري_لم_ينفوك_ينفوك_ينفوك_اسينك": "memori.llm.invoke.invoke.InvokeAsync",
    "ميموري_لم_ينفوك_ينفوك_ينفوك_اسينك_تدفق": "memori.llm.invoke.invoke.InvokeAsyncStream",
    "ميموري_لم_ينفوك_ينفوك_ينفوك_اسينك_تدفق_ينفوك": "memori.llm.invoke.invoke.InvokeAsyncStream.invoke",
    "ميموري_لم_ينفوك_ينفوك_ينفوك_اسينك_مكرر": "memori.llm.invoke.invoke.InvokeAsyncIterator",
    "ميموري_لم_ينفوك_ينفوك_ينفوك_اسينك_مكرر_ينفوك": "memori.llm.invoke.invoke.InvokeAsyncIterator.invoke",
    "ميموري_لم_ينفوك_ينفوك_ينفوك_اسينك_ينفوك": "memori.llm.invoke.invoke.InvokeAsync.invoke",
    "ميموري_لم_ينفوك_ينفوك_ينفوك_تدفق": "memori.llm.invoke.invoke.InvokeStream",
    "ميموري_لم_ينفوك_ينفوك_ينفوك_تدفق_ينفوك": "memori.llm.invoke.invoke.InvokeStream.invoke",
    "ميموري_لم_ينفوك_ينفوك_ينفوك_ينفوك": "memori.llm.invoke.invoke.Invoke.invoke",
    "ميموري_ميموري": "memori.Memori",
    "ميموري_ميموري_أغلق": "memori.Memori.close",
    "ميموري_ميموري_اتريبوتيون": "memori.Memori.attribution",
    "ميموري_ميموري_اجينت_ريكال": "memori.Memori.agent_recall",
    "ميموري_ميموري_اجينت_ريكال_سوماري": "memori.Memori.agent_recall_summary",
    "ميموري_ميموري_اجينت_فيدباك": "memori.Memori.agent_feedback",
    "ميموري_ميموري_اجينت_كومباكتيون": "memori.Memori.agent_compaction",
    "ميموري_ميموري_احذف_ينتيتي_ميموريس": "memori.Memori.delete_entity_memories",
    "ميموري_ميموري_بروفيسيون": "memori.Memori.provision",
    "ميموري_ميموري_جديد_سيسيون": "memori.Memori.new_session",
    "ميموري_ميموري_ريكال": "memori.Memori.recall",
    "ميموري_ميموري_ضبط_سيسيون": "memori.Memori.set_session",
    "ميموري_ميموري_كابتور_اجينت_تورن": "memori.Memori.capture_agent_turn",
    "ميموري_ميموري_يمبيد_تيكستس": "memori.Memori.embed_texts",
    "ميموري_يمبيد_تيكستس": "memori.embed_texts",
}

MEMORI_CONSTS = {
    "ميموري_بروفيسيونينج_TYPE_تشيكينج": "memori.provisioning.TYPE_CHECKING",
    "ميموري_بروفيسيونينج_بروفيديرس_تيدب_زيرو_افتراضي_TIDB_ZERO_URL": "memori.provisioning.providers.tidb_zero.DEFAULT_TIDB_ZERO_URL",
    "ميموري_لم_كلينتس_ديريكت_AGNO_جوجل_LLM_بروفيدير": "memori.llm.clients.direct.AGNO_GOOGLE_LLM_PROVIDER",
    "ميموري_لم_كلينتس_ديريكت_AGNO_فراميورك_بروفيدير": "memori.llm.clients.direct.AGNO_FRAMEWORK_PROVIDER",
    "ميموري_لم_كلينتس_ديريكت_انثروبيك_LLM_بروفيدير": "memori.llm.clients.direct.ANTHROPIC_LLM_PROVIDER",
    "ميموري_لم_كلينتس_ديريكت_بيدانتيك_AI_فراميورك_بروفيدير": "memori.llm.clients.direct.PYDANTIC_AI_FRAMEWORK_PROVIDER",
    "ميموري_لم_كلينتس_ديريكت_بيدانتيك_AI_وبيني_LLM_بروفيدير": "memori.llm.clients.direct.PYDANTIC_AI_OPENAI_LLM_PROVIDER",
    "ميموري_لم_كلينتس_ديريكت_جوجل_LLM_بروفيدير": "memori.llm.clients.direct.GOOGLE_LLM_PROVIDER",
    "ميموري_لم_كلينتس_ديريكت_ليتيلم_LLM_بروفيدير": "memori.llm.clients.direct.LITELLM_LLM_PROVIDER",
    "ميموري_لم_كلينتس_ديريكت_وبيني_LLM_بروفيدير": "memori.llm.clients.direct.OPENAI_LLM_PROVIDER",
    "ميموري_لم_كلينتس_فراميوركس_AGNO_فراميورك_بروفيدير": "memori.llm.clients.frameworks.AGNO_FRAMEWORK_PROVIDER",
    "ميموري_لم_كلينتس_فراميوركس_لانجتشين_تشاتبيدروك_LLM_بروفيدير": "memori.llm.clients.frameworks.LANGCHAIN_CHATBEDROCK_LLM_PROVIDER",
    "ميموري_لم_كلينتس_فراميوركس_لانجتشين_تشاتجوجليجيني_LLM_بروفيدير": "memori.llm.clients.frameworks.LANGCHAIN_CHATGOOGLEGENAI_LLM_PROVIDER",
    "ميموري_لم_كلينتس_فراميوركس_لانجتشين_تشاتفيرتيكسي_LLM_بروفيدير": "memori.llm.clients.frameworks.LANGCHAIN_CHATVERTEXAI_LLM_PROVIDER",
    "ميموري_لم_كلينتس_فراميوركس_لانجتشين_فراميورك_بروفيدير": "memori.llm.clients.frameworks.LANGCHAIN_FRAMEWORK_PROVIDER",
    "ميموري_لم_كلينتس_فراميوركس_لانجتشين_وبيني_LLM_بروفيدير": "memori.llm.clients.frameworks.LANGCHAIN_OPENAI_LLM_PROVIDER",
}

IMPORT_MODULES = ['memori', 'memori.agent', 'memori.llm.clients.direct', 'memori.llm.clients.frameworks', 'memori.llm.helpers.google_system_instruction', 'memori.llm.helpers.query_extraction', 'memori.llm.helpers.serialization', 'memori.llm.invoke.invoke', 'memori.llm.invoke.iterable', 'memori.llm.invoke.iterator', 'memori.llm.invoke.streaming', 'memori.llm.pipelines.conversation_injection', 'memori.llm.pipelines.post_invoke', 'memori.llm.pipelines.recall_injection', 'memori.provisioning', 'memori.provisioning.providers.tidb_zero']
IMPORT_CHECK = r"(?<![\w.])(?:memori)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MEMORI_HELP = [
    "# memori - مكتبة memori للغة APL",
]

_MEMORI_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _memori_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MEMORI_CONSTS:
        return MEMORI_CONSTS[word]
    if word in MEMORI_FUNCS:
        return MEMORI_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MEMORI_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MEMORI_TOKEN.sub(_memori_replace, text)
