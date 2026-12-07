#!/usr/bin/env node
const path = require('node:path');
const history = require('./native_question_log.cjs');
const { startChatQuestions } = require('./question_service.cjs');
const run = require('../sources/gar-vibe-remote/vibe-remote/pc/chat_questions.cjs');

module.exports = { ...history, startChatQuestions };
if (require.main === module) {
  void run({
    startChatQuestions,
    startSessions: require('./session_monitor.cjs').main,
    journalRoot: path.resolve(__dirname, '../.gar/chat-questions')
  });
}
