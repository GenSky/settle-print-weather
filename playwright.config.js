module.exports = {
  testDir: './tests',
  timeout: 30000,
  expect: { timeout: 5000 },
  use: { baseURL: 'http://127.0.0.1:4173', headless: true, viewport: { width: 390, height: 844 } },
  webServer: { command: 'node tests/server.js', port: 4173, reuseExistingServer: true },
  reporter: [['list']]
};
