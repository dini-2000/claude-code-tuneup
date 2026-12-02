# Testing and QA

Browser tests and test strategy: 15 skills in 2 packs. `./setup.sh --pack=testing` adds them all to the essentials, and each pack below can go on its own. [All packs](README.md)

## Browser and end-to-end tests

`./setup.sh --pack=testing/browser` adds 11 skills: Playwright commands (pw-*) and web app testing. It also puts `webapp-testing` in Claude's skill list, so Claude can use it mid-task without a search.

| Skill | What it does |
|---|---|
| [`browser-testing-with-devtools`](../skills/browser-testing-with-devtools/SKILL.md) | Tests in real browsers via Chrome DevTools MCP. |
| [`pw`](../skills/pw/SKILL.md) | Production-grade Playwright testing toolkit. |
| [`pw-browserstack`](../skills/pw-browserstack/SKILL.md) | Run tests on BrowserStack. |
| [`pw-coverage`](../skills/pw-coverage/SKILL.md) | Analyze test coverage gaps. |
| [`pw-fix`](../skills/pw-fix/SKILL.md) | Fix failing or flaky Playwright tests. |
| [`pw-generate`](../skills/pw-generate/SKILL.md) | Generate Playwright tests. |
| [`pw-init`](../skills/pw-init/SKILL.md) | Set up Playwright in a project. |
| [`pw-migrate`](../skills/pw-migrate/SKILL.md) | Migrate from Cypress or Selenium to Playwright. |
| [`pw-report`](../skills/pw-report/SKILL.md) | Generate test report. |
| [`pw-testrail`](../skills/pw-testrail/SKILL.md) | Sync tests with TestRail. |
| [`webapp-testing`](../skills/webapp-testing/SKILL.md) | Toolkit for interacting with and testing local web applications using Playwright. |

## Test strategy and suites

`./setup.sh --pack=testing/strategy` adds 4 skills: QA plans, API suites, mutation and property tests.

| Skill | What it does |
|---|---|
| [`api-test-suite-builder`](../skills/api-test-suite-builder/SKILL.md) | Use when the user asks to generate API tests, create integration test suites, test REST endpoints, or build contract tests. |
| [`mutation-testing`](../skills/mutation-testing/SKILL.md) | Configures mewt or muton campaigns, analyzes surviving mutants, and investigates bugs exposed by testing gaps. |
| [`property-based-testing`](../skills/property-based-testing/SKILL.md) | Writes, reviews, and debugs property-based tests — Hypothesis, fast-check, proptest, jqwik, rapid, and Echidna or Medusa for Solidity invariants. |
| [`senior-qa`](../skills/senior-qa/SKILL.md) | Generates unit tests, integration tests, and E2E tests for React/Next.js applications. |
