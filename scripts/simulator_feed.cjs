#!/usr/bin/env node
const feed = require('../sources/gar-vibe-remote/vibe-remote/pc/simulator_feed.cjs');
const { compactState } = require('./device_protocol.cjs');
const settings = { compactState, stateEndpoint: true };
module.exports = { startSimulatorFeed: options => feed.startSimulatorFeed(options, settings) };
if (require.main === module) void feed.run(settings);
