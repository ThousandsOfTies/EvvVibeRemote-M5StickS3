const protocol = require('../sources/gar-vibe-remote/vibe-remote/pc/device_protocol.cjs');
module.exports = {
  ...protocol,
  compactState: (state, fallback) => protocol.compactState(state, fallback, { freeText: true })
};
