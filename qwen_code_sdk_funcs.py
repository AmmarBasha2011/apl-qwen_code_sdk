"""مولّد تلقائياً — مكتبة qwen_code_sdk لـ APL.

مكتبة qwen_code_sdk للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية qwen_code_sdk، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

QWEN_CODE_SDK_FUNCS = {
    "قوين_كود_سدك_أنواع_بيرميسيون_الو_نتيجة": "qwen_code_sdk.types.PermissionAllowResult",
    "قوين_كود_سدك_أنواع_بيرميسيون_ديني_نتيجة": "qwen_code_sdk.types.PermissionDenyResult",
    "قوين_كود_سدك_أنواع_بيرميسيون_سوجيستيون": "qwen_code_sdk.types.PermissionSuggestion",
    "قوين_كود_سدك_أنواع_كان_وس_تول_كونتيكست": "qwen_code_sdk.types.CanUseToolContext",
    "قوين_كود_سدك_أنواع_كويري_خيارات": "qwen_code_sdk.types.QueryOptions",
    "قوين_كود_سدك_أنواع_كويري_خيارات_فروم_مابينج": "qwen_code_sdk.types.QueryOptions.from_mapping",
    "قوين_كود_سدك_أنواع_كويري_خيارات_قاموس": "qwen_code_sdk.types.QueryOptionsDict",
    "قوين_كود_سدك_أنواع_مهلة_خيارات": "qwen_code_sdk.types.TimeoutOptions",
    "قوين_كود_سدك_أنواع_مهلة_خيارات_فروم_مابينج": "qwen_code_sdk.types.TimeoutOptions.from_mapping",
    "قوين_كود_سدك_أنواع_مهلة_خيارات_قاموس": "qwen_code_sdk.types.TimeoutOptionsDict",
    "قوين_كود_سدك_بروتوكول_API_اسيستانت_ميساج": "qwen_code_sdk.protocol.APIAssistantMessage",
    "قوين_كود_سدك_بروتوكول_API_وسير_ميساج": "qwen_code_sdk.protocol.APIUserMessage",
    "قوين_كود_سدك_بروتوكول_CLI_بيرميسيون_دينيال": "qwen_code_sdk.protocol.CLIPermissionDenial",
    "قوين_كود_سدك_بروتوكول_CLI_كونترول_بيرميسيون_ريكويست": "qwen_code_sdk.protocol.CLIControlPermissionRequest",
    "قوين_كود_سدك_بروتوكول_CLI_كونترول_ريسبونس": "qwen_code_sdk.protocol.CLIControlResponse",
    "قوين_كود_سدك_بروتوكول_CLI_كونترول_ريكويست": "qwen_code_sdk.protocol.CLIControlRequest",
    "قوين_كود_سدك_بروتوكول_CLI_كونترول_سوبورتيد_كوماندس_ريكويست": "qwen_code_sdk.protocol.CLIControlSupportedCommandsRequest",
    "قوين_كود_سدك_بروتوكول_CLI_كونترول_ضبط_بيرميسيون_نمط_ريكويست": "qwen_code_sdk.protocol.CLIControlSetPermissionModeRequest",
    "قوين_كود_سدك_بروتوكول_CLI_كونترول_ضبط_موديل_ريكويست": "qwen_code_sdk.protocol.CLIControlSetModelRequest",
    "قوين_كود_سدك_بروتوكول_CLI_كونترول_مكب_ستاتوس_ريكويست": "qwen_code_sdk.protocol.CLIControlMcpStatusRequest",
    "قوين_كود_سدك_بروتوكول_CLI_كونترول_ينتيروبت_ريكويست": "qwen_code_sdk.protocol.CLIControlInterruptRequest",
    "قوين_كود_سدك_بروتوكول_CLI_كونترول_ينيتياليز_ريكويست": "qwen_code_sdk.protocol.CLIControlInitializeRequest",
    "قوين_كود_سدك_بروتوكول_MCP_سيرفير_حالة": "qwen_code_sdk.protocol.MCPServerState",
    "قوين_كود_سدك_بروتوكول_SDK_اسيستانت_ميساج": "qwen_code_sdk.protocol.SDKAssistantMessage",
    "قوين_كود_سدك_بروتوكول_SDK_بارتيال_اسيستانت_ميساج": "qwen_code_sdk.protocol.SDKPartialAssistantMessage",
    "قوين_كود_سدك_بروتوكول_SDK_سيستيم_ميساج": "qwen_code_sdk.protocol.SDKSystemMessage",
    "قوين_كود_سدك_بروتوكول_SDK_نتيجة_ميساج_خطأ": "qwen_code_sdk.protocol.SDKResultMessageError",
    "قوين_كود_سدك_بروتوكول_SDK_نتيجة_ميساج_سوكسيس": "qwen_code_sdk.protocol.SDKResultMessageSuccess",
    "قوين_كود_سدك_بروتوكول_SDK_وسير_ميساج": "qwen_code_sdk.protocol.SDKUserMessage",
    "قوين_كود_سدك_بروتوكول_انوتاتيون": "qwen_code_sdk.protocol.Annotation",
    "قوين_كود_سدك_بروتوكول_تول_نتيجة_بلوك": "qwen_code_sdk.protocol.ToolResultBlock",
    "قوين_كود_سدك_بروتوكول_تول_وس_بلوك": "qwen_code_sdk.protocol.ToolUseBlock",
    "قوين_كود_سدك_بروتوكول_ثينكينج_بلوك": "qwen_code_sdk.protocol.ThinkingBlock",
    "قوين_كود_سدك_بروتوكول_كونترول_ريسبونس_خطأ": "qwen_code_sdk.protocol.ControlResponseError",
    "قوين_كود_سدك_بروتوكول_كونترول_ريسبونس_سوكسيس": "qwen_code_sdk.protocol.ControlResponseSuccess",
    "قوين_كود_سدك_بروتوكول_كونترول_كانسيل_ريكويست": "qwen_code_sdk.protocol.ControlCancelRequest",
    "قوين_كود_سدك_بروتوكول_كونتينت_بلوك_إيقاف_يفينت": "qwen_code_sdk.protocol.ContentBlockStopEvent",
    "قوين_كود_سدك_بروتوكول_كونتينت_بلوك_بدء_يفينت": "qwen_code_sdk.protocol.ContentBlockStartEvent",
    "قوين_كود_سدك_بروتوكول_كونتينت_بلوك_فرق_يفينت": "qwen_code_sdk.protocol.ContentBlockDeltaEvent",
    "قوين_كود_سدك_بروتوكول_ميساج_إيقاف_تدفق_يفينت": "qwen_code_sdk.protocol.MessageStopStreamEvent",
    "قوين_كود_سدك_بروتوكول_ميساج_بدء_تدفق_يفينت": "qwen_code_sdk.protocol.MessageStartStreamEvent",
    "قوين_كود_سدك_بروتوكول_نتيجة_خطأ_وبجيكت": "qwen_code_sdk.protocol.ResultErrorObject",
    "قوين_كود_سدك_بروتوكول_نص_بلوك": "qwen_code_sdk.protocol.TextBlock",
    "قوين_كود_سدك_بروتوكول_هل_سدك_اسيستانت_ميساج": "qwen_code_sdk.protocol.is_sdk_assistant_message",
    "قوين_كود_سدك_بروتوكول_هل_سدك_بارتيال_اسيستانت_ميساج": "qwen_code_sdk.protocol.is_sdk_partial_assistant_message",
    "قوين_كود_سدك_بروتوكول_هل_سدك_سيستيم_ميساج": "qwen_code_sdk.protocol.is_sdk_system_message",
    "قوين_كود_سدك_بروتوكول_هل_سدك_نتيجة_ميساج": "qwen_code_sdk.protocol.is_sdk_result_message",
    "قوين_كود_سدك_بروتوكول_هل_سدك_وسير_ميساج": "qwen_code_sdk.protocol.is_sdk_user_message",
    "قوين_كود_سدك_بروتوكول_هل_كونترول_ريسبونس": "qwen_code_sdk.protocol.is_control_response",
    "قوين_كود_سدك_بروتوكول_هل_كونترول_ريكويست": "qwen_code_sdk.protocol.is_control_request",
    "قوين_كود_سدك_بروتوكول_هل_كونترول_كانسيل": "qwen_code_sdk.protocol.is_control_cancel",
    "قوين_كود_سدك_بروتوكول_وساج": "qwen_code_sdk.protocol.Usage",
    "قوين_كود_سدك_بروتوكول_يكستينديد_وساج": "qwen_code_sdk.protocol.ExtendedUsage",
    "قوين_كود_سدك_ترانسبورت_بروسيس_ترانسبورت": "qwen_code_sdk.transport.ProcessTransport",
    "قوين_كود_سدك_ترانسبورت_بروسيس_ترانسبورت_أغلق": "qwen_code_sdk.transport.ProcessTransport.close",
    "قوين_كود_سدك_ترانسبورت_بروسيس_ترانسبورت_اقرأ_ميساجيس": "qwen_code_sdk.transport.ProcessTransport.read_messages",
    "قوين_كود_سدك_ترانسبورت_بروسيس_ترانسبورت_اكتب": "qwen_code_sdk.transport.ProcessTransport.write",
    "قوين_كود_سدك_ترانسبورت_بروسيس_ترانسبورت_انتظار_فور_يكسيت": "qwen_code_sdk.transport.ProcessTransport.wait_for_exit",
    "قوين_كود_سدك_ترانسبورت_بروسيس_ترانسبورت_بدء": "qwen_code_sdk.transport.ProcessTransport.start",
    "قوين_كود_سدك_ترانسبورت_بروسيس_ترانسبورت_درين": "qwen_code_sdk.transport.ProcessTransport.drain",
    "قوين_كود_سدك_ترانسبورت_بروسيس_ترانسبورت_نهاية_ينبوت": "qwen_code_sdk.transport.ProcessTransport.end_input",
    "قوين_كود_سدك_ترانسبورت_بريبار_سباون_معلومات": "qwen_code_sdk.transport.prepare_spawn_info",
    "قوين_كود_سدك_ترانسبورت_بويلد_كلي_ارجومينتس": "qwen_code_sdk.transport.build_cli_arguments",
    "قوين_كود_سدك_ترانسبورت_سباون_معلومات": "qwen_code_sdk.transport.SpawnInfo",
    "قوين_كود_سدك_تزامن_كويري_تزامن_كويري": "qwen_code_sdk.sync_query.SyncQuery",
    "قوين_كود_سدك_تزامن_كويري_تزامن_كويري_أغلق": "qwen_code_sdk.sync_query.SyncQuery.close",
    "قوين_كود_سدك_تزامن_كويري_تزامن_كويري_جلب_سيسيون_يد": "qwen_code_sdk.sync_query.SyncQuery.get_session_id",
    "قوين_كود_سدك_تزامن_كويري_تزامن_كويري_سوبورتيد_كوماندس": "qwen_code_sdk.sync_query.SyncQuery.supported_commands",
    "قوين_كود_سدك_تزامن_كويري_تزامن_كويري_ضبط_بيرميسيون_نمط": "qwen_code_sdk.sync_query.SyncQuery.set_permission_mode",
    "قوين_كود_سدك_تزامن_كويري_تزامن_كويري_ضبط_موديل": "qwen_code_sdk.sync_query.SyncQuery.set_model",
    "قوين_كود_سدك_تزامن_كويري_تزامن_كويري_مكب_سيرفير_ستاتوس": "qwen_code_sdk.sync_query.SyncQuery.mcp_server_status",
    "قوين_كود_سدك_تزامن_كويري_تزامن_كويري_هل_كلوسيد": "qwen_code_sdk.sync_query.SyncQuery.is_closed",
    "قوين_كود_سدك_تزامن_كويري_تزامن_كويري_ينتيروبت": "qwen_code_sdk.sync_query.SyncQuery.interrupt",
    "قوين_كود_سدك_جسون_أسطر_بارس_جسون_سطر": "qwen_code_sdk.json_lines.parse_json_line",
    "قوين_كود_سدك_جسون_أسطر_سيرياليز_جسون_سطر": "qwen_code_sdk.json_lines.serialize_json_line",
    "قوين_كود_سدك_فاليداتيون_فاليدات_سيسيون_يد": "qwen_code_sdk.validation.validate_session_id",
    "قوين_كود_سدك_فاليداتيون_فاليدات_كويري_خيارات": "qwen_code_sdk.validation.validate_query_options",
    "قوين_كود_سدك_كويري_تزامن": "qwen_code_sdk.query_sync",
    "قوين_كود_سدك_يرورس_ابورت_خطأ": "qwen_code_sdk.errors.AbortError",
    "قوين_كود_سدك_يرورس_بروسيس_يكسيت_خطأ": "qwen_code_sdk.errors.ProcessExitError",
    "قوين_كود_سدك_يرورس_فاليداتيون_خطأ": "qwen_code_sdk.errors.ValidationError",
    "قوين_كود_سدك_يرورس_قوين_SDK_خطأ": "qwen_code_sdk.errors.QwenSDKError",
    "قوين_كود_سدك_يرورس_كونترول_ريكويست_مهلة_خطأ": "qwen_code_sdk.errors.ControlRequestTimeoutError",
}

QWEN_CODE_SDK_CONSTS = {
    "قوين_كود_سدك_فاليداتيون_RFC_4122": "qwen_code_sdk.validation.RFC_4122",
}

IMPORT_MODULES = ['qwen_code_sdk', 'qwen_code_sdk.errors', 'qwen_code_sdk.json_lines', 'qwen_code_sdk.protocol', 'qwen_code_sdk.query', 'qwen_code_sdk.sync_query', 'qwen_code_sdk.transport', 'qwen_code_sdk.types', 'qwen_code_sdk.validation']
IMPORT_CHECK = r"(?<![\w.])(?:qwen_code_sdk)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

QWEN_CODE_SDK_HELP = [
    "# qwen_code_sdk - مكتبة qwen_code_sdk للغة APL",
]

_QWEN_CODE_SDK_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _qwen_code_sdk_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in QWEN_CODE_SDK_CONSTS:
        return QWEN_CODE_SDK_CONSTS[word]
    if word in QWEN_CODE_SDK_FUNCS:
        return QWEN_CODE_SDK_FUNCS[word] + (open_paren or "")
    return match.group(0)


def QWEN_CODE_SDK_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _QWEN_CODE_SDK_TOKEN.sub(_qwen_code_sdk_replace, text)
