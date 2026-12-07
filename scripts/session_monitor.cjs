#!/usr/bin/env node
const path = require('node:path');
const { CodexAppClient } = require('./codex_app_client.cjs');
const { findRollout } = require('./native_question_log.cjs');
const { startChatQuestions } = require('./question_service.cjs');
const createSessionMonitor = require('../sources/gar-vibe-remote/vibe-remote/pc/session_monitor.cjs');
const monitor = createSessionMonitor({
  CodexAppClient, findRollout, startChatQuestions,
  defaultJournalRoot: path.resolve(__dirname, '../.gar/chat-questions')
});
module.exports = monitor;
if (require.main === module) void monitor.run();
