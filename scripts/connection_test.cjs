#!/usr/bin/env node
const { run } = require('../sources/gar-vibe-remote/vibe-remote/pc/connection_test.cjs');
if (require.main === module) void run();
