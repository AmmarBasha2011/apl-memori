Last updated: 2026-12-19

# مكتبة memori للغة APL

مكتبة memori للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `memori`.

## التثبيت

```
عمار مكتبة تحميل memori
```

أو من داخل مشروعك:

```apl
استورد memori
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `memori`، فلازم تكون متسطبة:

```
pip install memori
```

## الكلمات اللي بتضيفها

**103 عنصراً عربياً** (الدوال: 87، الثوابت: 16).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `ميموري_اجينت_اجينت` | `memori.agent.Agent` | دالة |
| `ميموري_اجينت_اجينت_ريكال` | `memori.agent.Agent.recall` | دالة |
| `ميموري_اجينت_اجينت_ريكال_سوماري` | `memori.agent.Agent.recall_summary` | دالة |
| `ميموري_اجينت_اجينت_فيدباك` | `memori.agent.Agent.feedback` | دالة |
| `ميموري_اجينت_اجينت_كابتور_تورن` | `memori.agent.Agent.capture_turn` | دالة |
| `ميموري_اجينت_اجينت_كومباكتيون` | `memori.agent.Agent.compaction` | دالة |
| `ميموري_بروفيسيونينج_بروفيديرس_تيدب_زيرو_بارس_تيدب_زيرو_ريسبونس` | `memori.provisioning.providers.tidb_zero.parse_tidb_zero_response` | دالة |
| `ميموري_بروفيسيونينج_بروفيديرس_تيدب_زيرو_بروفيسيون_تيدب_زيرو` | `memori.provisioning.providers.tidb_zero.provision_tidb_zero` | دالة |
| `ميموري_بروفيسيونينج_بروفيسيون_ميموري` | `memori.provisioning.provision_memori` | دالة |
| `ميموري_بروفيسيونينج_جلب_بروفيسيون_نتيجة` | `memori.provisioning.get_provision_result` | دالة |
| `ميموري_لم_بيبيلينيس_بوست_ينفوك_فورمات_اوجمينتاتيون_ينبوت` | `memori.llm.pipelines.post_invoke.format_augmentation_input` | دالة |
| `ميموري_لم_بيبيلينيس_بوست_ينفوك_فورمات_بيلود` | `memori.llm.pipelines.post_invoke.format_payload` | دالة |
| `ميموري_لم_بيبيلينيس_بوست_ينفوك_هاندل_بوست_ريسبونس` | `memori.llm.pipelines.post_invoke.handle_post_response` | دالة |
| `ميموري_لم_بيبيلينيس_ريكال_ينجيكتيون_فورمات_ريكاليد_سوماري_أسطر` | `memori.llm.pipelines.recall_injection.format_recalled_summary_lines` | دالة |
| `ميموري_لم_بيبيلينيس_ريكال_ينجيكتيون_فورمات_ريكاليد_فاكت_أسطر` | `memori.llm.pipelines.recall_injection.format_recalled_fact_lines` | دالة |
| `ميموري_لم_بيبيلينيس_ريكال_ينجيكتيون_ينجيكت_ريكاليد_فاكتس` | `memori.llm.pipelines.recall_injection.inject_recalled_facts` | دالة |
| `ميموري_لم_بيبيلينيس_كونفيرساتيون_ينجيكتيون_ينجيكت_كونفيرساتيون_ميساجيس` | `memori.llm.pipelines.conversation_injection.inject_conversation_messages` | دالة |
| `ميموري_لم_ريجيستري` | `memori.LlmRegistry` | دالة |
| `ميموري_لم_ريجيستري_ريجيستير` | `memori.LlmRegistry.register` | دالة |
| `ميموري_لم_كلينتس_ديريكت_X_ي` | `memori.llm.clients.direct.XAi` | دالة |
| `ميموري_لم_كلينتس_ديريكت_X_ي_ريجيستير` | `memori.llm.clients.direct.XAi.register` | دالة |
| `ميموري_لم_كلينتس_ديريكت_افتح_ي` | `memori.llm.clients.direct.OpenAi` | دالة |
| `ميموري_لم_كلينتس_ديريكت_افتح_ي_ريجيستير` | `memori.llm.clients.direct.OpenAi.register` | دالة |
| `ميموري_لم_كلينتس_ديريكت_انثروبيك` | `memori.llm.clients.direct.Anthropic` | دالة |
| `ميموري_لم_كلينتس_ديريكت_انثروبيك_ريجيستير` | `memori.llm.clients.direct.Anthropic.register` | دالة |
| `ميموري_لم_كلينتس_ديريكت_بيدانتيك_ي` | `memori.llm.clients.direct.PydanticAi` | دالة |
| `ميموري_لم_كلينتس_ديريكت_بيدانتيك_ي_ريجيستير` | `memori.llm.clients.direct.PydanticAi.register` | دالة |
| `ميموري_لم_كلينتس_ديريكت_جوجل` | `memori.llm.clients.direct.Google` | دالة |
| `ميموري_لم_كلينتس_ديريكت_جوجل_ريجيستير` | `memori.llm.clients.direct.Google.register` | دالة |
| `ميموري_لم_كلينتس_ديريكت_ليت_LLM` | `memori.llm.clients.direct.LiteLLM` | دالة |
| `ميموري_لم_كلينتس_ديريكت_ليت_LLM_ريجيستير` | `memori.llm.clients.direct.LiteLLM.register` | دالة |
| `ميموري_لم_كلينتس_فراميوركس_اجنو` | `memori.llm.clients.frameworks.Agno` | دالة |
| `ميموري_لم_كلينتس_فراميوركس_اجنو_ريجيستير` | `memori.llm.clients.frameworks.Agno.register` | دالة |
| `ميموري_لم_كلينتس_فراميوركس_لانج_سلسلة` | `memori.llm.clients.frameworks.LangChain` | دالة |
| `ميموري_لم_كلينتس_فراميوركس_لانج_سلسلة_ريجيستير` | `memori.llm.clients.frameworks.LangChain.register` | دالة |
| `ميموري_لم_هيلبيرس_جوجل_سيستيم_ينستروكتيون_ألحق_إلى_جزء_وبج` | `memori.llm.helpers.google_system_instruction.append_to_part_obj` | دالة |
| `ميموري_لم_هيلبيرس_جوجل_سيستيم_ينستروكتيون_ألحق_إلى_جوجل_سيستيم_ينستروكتيون_قاموس` | `memori.llm.helpers.google_system_instruction.append_to_google_system_instruction_dict` | دالة |
| `ميموري_لم_هيلبيرس_جوجل_سيستيم_ينستروكتيون_ألحق_إلى_جوجل_سيستيم_ينستروكتيون_وبج` | `memori.llm.helpers.google_system_instruction.append_to_google_system_instruction_obj` | دالة |
| `ميموري_لم_هيلبيرس_جوجل_سيستيم_ينستروكتيون_ألحق_إلى_قائمة` | `memori.llm.helpers.google_system_instruction.append_to_list` | دالة |
| `ميموري_لم_هيلبيرس_جوجل_سيستيم_ينستروكتيون_ألحق_إلى_قائمة_وبج` | `memori.llm.helpers.google_system_instruction.append_to_list_obj` | دالة |
| `ميموري_لم_هيلبيرس_جوجل_سيستيم_ينستروكتيون_ألحق_إلى_كونتينت_قاموس` | `memori.llm.helpers.google_system_instruction.append_to_content_dict` | دالة |
| `ميموري_لم_هيلبيرس_جوجل_سيستيم_ينستروكتيون_ألحق_إلى_كونتينت_وبج` | `memori.llm.helpers.google_system_instruction.append_to_content_obj` | دالة |
| `ميموري_لم_هيلبيرس_جوجل_سيستيم_ينستروكتيون_ينجيكت_جوجل_سيستيم_ينستروكتيون` | `memori.llm.helpers.google_system_instruction.inject_google_system_instruction` | دالة |
| `ميموري_لم_هيلبيرس_سيرياليزاتيون_جلب_ريسبونس_كونتينت` | `memori.llm.helpers.serialization.get_response_content` | دالة |
| `ميموري_لم_هيلبيرس_سيرياليزاتيون_ساف_انسخ` | `memori.llm.helpers.serialization.safe_copy` | دالة |
| `ميموري_لم_هيلبيرس_سيرياليزاتيون_فورمات_ريسبونس` | `memori.llm.helpers.serialization.format_response` | دالة |
| `ميموري_لم_هيلبيرس_سيرياليزاتيون_فورمات_كوارجس` | `memori.llm.helpers.serialization.format_kwargs` | دالة |
| `ميموري_لم_هيلبيرس_سيرياليزاتيون_قاموس_إلى_جسون` | `memori.llm.helpers.serialization.dict_to_json` | دالة |
| `ميموري_لم_هيلبيرس_سيرياليزاتيون_كونفيرت_إلى_جسون` | `memori.llm.helpers.serialization.convert_to_json` | دالة |
| `ميموري_لم_هيلبيرس_سيرياليزاتيون_نص_وبجيكت_مابينج` | `memori.llm.helpers.serialization.str_object_mapping` | دالة |
| `ميموري_لم_هيلبيرس_كويري_يكستراكتيون_يكستراكت_فروم_كونتينتس` | `memori.llm.helpers.query_extraction.extract_from_contents` | دالة |
| `ميموري_لم_هيلبيرس_كويري_يكستراكتيون_يكستراكت_نص_فروم_أجزاء` | `memori.llm.helpers.query_extraction.extract_text_from_parts` | دالة |
| `ميموري_لم_هيلبيرس_كويري_يكستراكتيون_يكستراكت_وسير_كويري` | `memori.llm.helpers.query_extraction.extract_user_query` | دالة |
| `ميموري_لم_ينفوك_ستريمينج_ستريمينج_بودي` | `memori.llm.invoke.streaming.StreamingBody` | دالة |
| `ميموري_لم_ينفوك_ستريمينج_ستريمينج_بودي_اقرأ` | `memori.llm.invoke.streaming.StreamingBody.read` | دالة |
| `ميموري_لم_ينفوك_ستريمينج_ستريمينج_بودي_كونفيجور_ريكويست` | `memori.llm.invoke.streaming.StreamingBody.configure_request` | دالة |
| `ميموري_لم_ينفوك_ستريمينج_ستريمينج_بودي_كونفيجور_ينفوك` | `memori.llm.invoke.streaming.StreamingBody.configure_invoke` | دالة |
| `ميموري_لم_ينفوك_مكرر_اسينك_مكرر` | `memori.llm.invoke.iterator.AsyncIterator` | دالة |
| `ميموري_لم_ينفوك_مكرر_مكرر` | `memori.llm.invoke.iterator.Iterator` | دالة |
| `ميموري_لم_ينفوك_يتيرابل_يتيرابل` | `memori.llm.invoke.iterable.Iterable` | دالة |
| `ميموري_لم_ينفوك_يتيرابل_يتيرابل_كونفيجور_ريكويست` | `memori.llm.invoke.iterable.Iterable.configure_request` | دالة |
| `ميموري_لم_ينفوك_يتيرابل_يتيرابل_كونفيجور_ينفوك` | `memori.llm.invoke.iterable.Iterable.configure_invoke` | دالة |
| `ميموري_لم_ينفوك_ينفوك_ينفوك` | `memori.llm.invoke.invoke.Invoke` | دالة |
| `ميموري_لم_ينفوك_ينفوك_ينفوك_اسينك` | `memori.llm.invoke.invoke.InvokeAsync` | دالة |
| `ميموري_لم_ينفوك_ينفوك_ينفوك_اسينك_تدفق` | `memori.llm.invoke.invoke.InvokeAsyncStream` | دالة |
| `ميموري_لم_ينفوك_ينفوك_ينفوك_اسينك_تدفق_ينفوك` | `memori.llm.invoke.invoke.InvokeAsyncStream.invoke` | دالة |
| `ميموري_لم_ينفوك_ينفوك_ينفوك_اسينك_مكرر` | `memori.llm.invoke.invoke.InvokeAsyncIterator` | دالة |
| `ميموري_لم_ينفوك_ينفوك_ينفوك_اسينك_مكرر_ينفوك` | `memori.llm.invoke.invoke.InvokeAsyncIterator.invoke` | دالة |
| `ميموري_لم_ينفوك_ينفوك_ينفوك_اسينك_ينفوك` | `memori.llm.invoke.invoke.InvokeAsync.invoke` | دالة |
| `ميموري_لم_ينفوك_ينفوك_ينفوك_تدفق` | `memori.llm.invoke.invoke.InvokeStream` | دالة |
| `ميموري_لم_ينفوك_ينفوك_ينفوك_تدفق_ينفوك` | `memori.llm.invoke.invoke.InvokeStream.invoke` | دالة |
| `ميموري_لم_ينفوك_ينفوك_ينفوك_ينفوك` | `memori.llm.invoke.invoke.Invoke.invoke` | دالة |
| `ميموري_ميموري` | `memori.Memori` | دالة |
| `ميموري_ميموري_أغلق` | `memori.Memori.close` | دالة |
| `ميموري_ميموري_اتريبوتيون` | `memori.Memori.attribution` | دالة |
| `ميموري_ميموري_اجينت_ريكال` | `memori.Memori.agent_recall` | دالة |
| `ميموري_ميموري_اجينت_ريكال_سوماري` | `memori.Memori.agent_recall_summary` | دالة |
| `ميموري_ميموري_اجينت_فيدباك` | `memori.Memori.agent_feedback` | دالة |
| `ميموري_ميموري_اجينت_كومباكتيون` | `memori.Memori.agent_compaction` | دالة |
| `ميموري_ميموري_احذف_ينتيتي_ميموريس` | `memori.Memori.delete_entity_memories` | دالة |
| `ميموري_ميموري_بروفيسيون` | `memori.Memori.provision` | دالة |
| `ميموري_ميموري_جديد_سيسيون` | `memori.Memori.new_session` | دالة |
| `ميموري_ميموري_ريكال` | `memori.Memori.recall` | دالة |
| `ميموري_ميموري_ضبط_سيسيون` | `memori.Memori.set_session` | دالة |
| `ميموري_ميموري_كابتور_اجينت_تورن` | `memori.Memori.capture_agent_turn` | دالة |
| `ميموري_ميموري_يمبيد_تيكستس` | `memori.Memori.embed_texts` | دالة |
| `ميموري_يمبيد_تيكستس` | `memori.embed_texts` | دالة |
| `ميموري_بروفيسيونينج_TYPE_تشيكينج` | `memori.provisioning.TYPE_CHECKING` | ثابت |
| `ميموري_بروفيسيونينج_بروفيديرس_تيدب_زيرو_افتراضي_TIDB_ZERO_URL` | `memori.provisioning.providers.tidb_zero.DEFAULT_TIDB_ZERO_URL` | ثابت |
| `ميموري_لم_كلينتس_ديريكت_AGNO_جوجل_LLM_بروفيدير` | `memori.llm.clients.direct.AGNO_GOOGLE_LLM_PROVIDER` | ثابت |
| `ميموري_لم_كلينتس_ديريكت_AGNO_فراميورك_بروفيدير` | `memori.llm.clients.direct.AGNO_FRAMEWORK_PROVIDER` | ثابت |
| `ميموري_لم_كلينتس_ديريكت_انثروبيك_LLM_بروفيدير` | `memori.llm.clients.direct.ANTHROPIC_LLM_PROVIDER` | ثابت |
| `ميموري_لم_كلينتس_ديريكت_بيدانتيك_AI_فراميورك_بروفيدير` | `memori.llm.clients.direct.PYDANTIC_AI_FRAMEWORK_PROVIDER` | ثابت |
| `ميموري_لم_كلينتس_ديريكت_بيدانتيك_AI_وبيني_LLM_بروفيدير` | `memori.llm.clients.direct.PYDANTIC_AI_OPENAI_LLM_PROVIDER` | ثابت |
| `ميموري_لم_كلينتس_ديريكت_جوجل_LLM_بروفيدير` | `memori.llm.clients.direct.GOOGLE_LLM_PROVIDER` | ثابت |
| `ميموري_لم_كلينتس_ديريكت_ليتيلم_LLM_بروفيدير` | `memori.llm.clients.direct.LITELLM_LLM_PROVIDER` | ثابت |
| `ميموري_لم_كلينتس_ديريكت_وبيني_LLM_بروفيدير` | `memori.llm.clients.direct.OPENAI_LLM_PROVIDER` | ثابت |
| `ميموري_لم_كلينتس_فراميوركس_AGNO_فراميورك_بروفيدير` | `memori.llm.clients.frameworks.AGNO_FRAMEWORK_PROVIDER` | ثابت |
| `ميموري_لم_كلينتس_فراميوركس_لانجتشين_تشاتبيدروك_LLM_بروفيدير` | `memori.llm.clients.frameworks.LANGCHAIN_CHATBEDROCK_LLM_PROVIDER` | ثابت |
| `ميموري_لم_كلينتس_فراميوركس_لانجتشين_تشاتجوجليجيني_LLM_بروفيدير` | `memori.llm.clients.frameworks.LANGCHAIN_CHATGOOGLEGENAI_LLM_PROVIDER` | ثابت |
| `ميموري_لم_كلينتس_فراميوركس_لانجتشين_تشاتفيرتيكسي_LLM_بروفيدير` | `memori.llm.clients.frameworks.LANGCHAIN_CHATVERTEXAI_LLM_PROVIDER` | ثابت |
| `ميموري_لم_كلينتس_فراميوركس_لانجتشين_فراميورك_بروفيدير` | `memori.llm.clients.frameworks.LANGCHAIN_FRAMEWORK_PROVIDER` | ثابت |
| `ميموري_لم_كلينتس_فراميوركس_لانجتشين_وبيني_LLM_بروفيدير` | `memori.llm.clients.frameworks.LANGCHAIN_OPENAI_LLM_PROVIDER` | ثابت |
