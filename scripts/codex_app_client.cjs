const { CodexAppClient: SharedClient } = require('../sources/gar-vibe-remote/vibe-remote/pc/codex_app_client.cjs');
const { NativeChatReply } = require('./native_chat_reply.cjs');

class CodexAppClient extends SharedClient {
  constructor({ timeoutMs = 8000, nativeReplies = new NativeChatReply({ timeoutMs }), ...options } = {}) {
    super({ ...options, timeoutMs, nativeReplies });
  }
}

module.exports = { CodexAppClient };
