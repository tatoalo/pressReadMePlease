# Changelog

## [v4.0.3] - 2026-12-13

- 🔧 Retry the PressReader sign-in when the request fails without a response

## [v4.0.2] - 2026-12-12

- 🔧 Retry the PressReader sign-in when Cloudflare challenges it

## [v4.0.1] - 2026-12-09

- 🔧 Chrome identity addition
- 🔧 Detect `cf-mitigated: challenge` sign-in responses

## [v4.0.0] - 2026-11-25

- ⚡ 4.2x faster happy path
- 🚨 Fixed a false success (failure as renewal)
- 🔧 Fixed MLOL wrong-credentials detection
- 🔧 Fixed MLOL and PressReader logout
- 🔧 Fixed PressReader `403` detection on the current sign-in endpoints
- 🔔 MLOL library messages are notified again
- 🔔 Heads-up notification when the session is signed in but access cannot be confirmed
- 🧯 Telegram requests now time out and a failed notification never aborts the flow

## [v3.3.1] - 2026-10-24

- Maintenance updates

## [v3.3.0] - 2026-10-16

- 🔄 Cleaner renewal buffer
- 🔧 Schedule renewals by calendar date so execution-time drift cannot skip a renewal
- 🔧 Separate the renewal cadence from the expected two-day countdown after renewal
- 🧹 Updated deps

## [v3.2.3] - 2026-10-15

- 🔧 Wait for the new MLOL ALTCHA gate on the Edicola search
- 🔧 Made MLOL `networkidle` waits best-effort (15s)

## [v3.2.2] - 2026-10-08

- 🔧 Dismiss the new MLOL "Comunicazione agli utenti" modal that blocked the "Sfoglia online" click

## [v3.2.1] - 2026-10-01

- 🚨 Fixed Dependabot security alerts: `urllib3` to `v2.8.0` and `virtualenv` to `v21.14.2`

## [v3.2.0] - 2026-10-01

- ⏫ Upgraded to Logfire `v5` and Playwright `v1.63.0`
- 🧹 Upgraded deps (pydantic, tomlkit, certifi, ruff, pre-commit) and refreshed the uv lockfile
- 👷 Upgraded `actions/setup-python` to `v7` and `astral-sh/setup-uv` to `v10`
- 🔧 Pinned CI lint to the project's ruff version and kept the pre-`0.16` lint rule set
- 🐍 Dropped Python `3.10` support ahead of its end of life, minimum is now `3.11`

## [v3.1.15] - 2026-07-05

- 🧹 Upgraded dependencies and refreshed the uv lockfile
- ⏫ Upgraded GitHub Actions and pre-commit hooks
- 🐍 Added CI coverage for Python `3.14`
- 📖 Updated the README Python support range

## [v3.1.14] - 2026-06-20

- 🔧 Dismiss new MLOL onboarding modal
- 🧹 Upgraded deps

## [v3.1.13] - 2026-06-12

- 🧹 Upgraded deps

## [v3.1.12] - 2026-05-17

- 🚨 Fixed Dependabot security alerts

## [v3.1.11] - 2026-05-17

- 🔧 Fixed MLOL automation after the May 2026 redesign changed clean-page login, Edicola navigation, PressReader launch, and logout selectors
- 🧯 Removed infinite Playwright waits from MLOL, PressReader, and Chromium defaults
- 🧹 Upgraded dependencies and refreshed the uv lockfile

## [v3.1.10] - 2026-03-20

- 🔧 Fixed flow false negatives when `freeAccessTime` is not available but user session is authenticated
- 👨‍🔧 Fixed flaky PressReader logout interactions caused by detached DOM elements

## [v3.1.9] - 2026-03-15

- ⏫ Upgraded all Docker workflow actions (metadata-action v6, build-push-action v7, setup-buildx-action v4, login-action v4)
- 🧹 Upgraded deps (certifi)

## [v3.1.8] - 2026-02-12

- 🔧 Fixed false-negative flow verification when landing on detail page
- ⏫ Upgraded to Playwright `v1.58.0`
- 🧹 Upgraded deps

## [v3.1.7] - 2026-01-12

- 🔧 Fixed logfire configuration not being loaded from `config.toml`
- 🪵 Added standard library logging integration with Logfire via `LogfireLoggingHandler`

## [v3.1.6] - 2026-01-11

- 🔥 Added optional Logfire support for cloud logging (via `logfire_token` in config.toml)
- 🍪 Fixed cookie consent dialog blocking page interactions
- 🧹 Upgraded deps (playwright, pytest, certifi, pillow)

## [v3.1.5] - 2025-12-06

- 🚨 `urllib3` high CVSS fix

## [v3.1.4] - 2025-12-05

- 👨‍🔧 Fixed broken login btn strict mode violation
-  🧹 Upgraded deps
- ⏫ Upgraded all workflow actions

## [v3.1.3] - 2025-10-29

- 👨‍🔧 Actually fixing cronjob

## [v3.1.2] - 2025-10-28

- 👨‍🔧 Fixed broken main cronjob
- 🔧 Added E2E startup script
- 🧹 Upgraded deps

## [v3.1.1] - 2025-10-26

- 🎯 **Modal Notification System**: Disk-caching to prevent duplicate modal notifications
- 🐍 Replaced `Tuple` with `tuple` in type annotations across codebase
- ⏫ Upgraded to `ubuntu` `24.04`

## [v3.1.0] - 2025-10-05

- 🎯 **Smart execution flow control**: Introduced intelligent execution tracking with `running_log.txt`
  - Flow now runs every 2 days instead of weekly (configurable via `CORRECT_FLOW_DAYS_RESET`)
  - Automatic retry on failed executions regardless of time interval
  - Persistent execution state tracking (timestamp + success status)
  - Daily cron job with business logic handling execution schedule
- 🧪 **Enhanced test coverage**: Added comprehensive unit tests for execution flow logic
  - Tests for `should_execute_flow()` covering all execution scenarios
  - Tests for `_last_execution_time()` and `update_last_execution_time()`
  - Tests for failure recovery and retry mechanisms
- 🐍 Added support for Python `3.13`
- ⏫ Upgraded to Playwright `v1.55.0`
- 🧹 Updated dependencies (pydantic, pytest, requests, tomlkit, certifi, typing-extensions)
- 🔧 Improved error handling and execution flow verification
- 🗑️ Removed unused `PYTHONPATH` environment variable from Dockerfile

## [v3.0.13] - 2025-07-11

- 🔄 Migrated to `freeAccessTime` data-bind selector
- ⏫ Upgraded to Playwright `v1.53.0`
- 🧹 Updated other dependencies

## [v3.0.12] - 2025-05-20

- 👨‍🔧 Fixed circular dependency issue via dependency injection
- ⏫ Upgraded to Playwright `v1.52.0`
- 🧹 Updated some other dependencies

## [v3.0.11] - 2025-05-13

- 🔄 Migrated from `Poetry` to `uv` for dependency management
- 🔁 Updated dependency installation flow to use `pyproject.toml` directly
- 🏗 Migrated CI/CD test pipeline

## [v3.0.10] - 2025-03-17

- 🐍 Introduced support for Python `3.12`
- 👨‍🔧 Fixed broken reference

## [v3.0.9] - 2025-03-06

- 🚧 Introduced `handle_errors` decorator to manage common error reporting and cleanup tasks
- 👨‍🔧 Fixed broken `.btn-hotspot` reference which was leading to useless screenshot + trace reporting
- ⏫ Upgraded to Playwright `v1.50.0`
- 🧹 Updated some other dependencies

## [v3.0.8] - 2024-04-14

- ⏫ Upgraded to Playwright `v1.43.0`
- 🧹 Updated some other dependencies

## [v3.0.7] - 2024-01-20

- ⏫ Upgraded to Playwright `v1.41.0`
- 🧹 Updated some other dependencies

## [v3.0.6] - 2023-09-04

- ⏫ Upgraded to Playwright `v1.37.0`
- 🧹 Updated some other dependencies
- 📖 Updated `Configuration` validators and fixed `telegram_chat_id`

## [v3.0.5] - 2023-05-28

- ⏫ Upgraded to Playwright `v1.34.0`
- 🧹 Updated some other dependencies

## [v3.0.4] - 2023-04-15

- ⤴️ Migrated to `22.04 LTS` base image
- ⏫ Upgraded to Playwright `v1.32.1`
- 🧹 Updated some other dependencies

## [v3.0.3] - 2023-02-26

- ⏫ Upgraded to Playwright `v1.31.0`
- 🧹 Updated some other dependencies

## [v3.0.2] - 2022-12-12 🎅🏻 🎄

- 👨‍🔧 Fixed Screenshot client logic
- 🥽 Safer verification of the execution flow w/out Configuration setup
- ⏫ Upgraded to Playwright `v1.28.0`
- 📖 Added instructions for setup w/out Docker
- 🐍 Introduced support for Python `3.11.1`

## [v3.0.1] - 2022-11-18

- 🐳 Improved Dockerfile
- 👨‍🔧 Fixed Docker-compose issue
- 🪵 Added logging support

## [v3.0.0] - 2022-10-13

- ☁️ CF workaround implemented
- 🛂 Integrated control flow
- 🕶 Added black support
- 📖 Updated reqs
- 🏷 Supported multiple tags
- 🏗 Built CI/CD pipeline
- 🪪 Implemented brand new credentials flow
- 🖥 Entirely rewritten Chromium class
- 📬 Entirely rewritten logic around Notifier instantiation
- 🐳 Improved Dockerfile
- 🔖 Migrated deps management to Poetry (still in hybrid mode, not entirely depending on it)
- 🧪 Extended and improved testing suite
- ⏫ Upgraded to Playwright `v1.26.1`

## 2.0.4 - 2022-05-29

- ⏫ Upgraded to Playwright `v1.22.0`

## 2.0.3 - 2022-04-20

- ⏫ Upgraded to Playwright `v1.21.0`

## 2.0.2 - 2022-03-19

- ⏫ Updated to Playwright `v1.20.0`
- 👨‍🔧 Fixed DNS not resolving issue
- ⏰ Crontab correctly running on `ubuntu` image

## 2.0.1 - 2022-03-11

- 👨‍🔧 Fixed cron failure

## 2.0.0 - 2022-03-10

- 🔥 Migrated _pressReadMePlease_ to [Playwright](https://playwright.dev)
- ⚡️ Faster automation flow
- 💤 Removed manual `time.sleep` patterns that were previously used, wasting CPU cycles
- 💪🏻 More robust items selections and querying
- 🐞 Added support for debugging trace
- 📥 Added telegram support for debugging trace
- 😿 Migrated from `alpine` to `ubuntu` as base image
- 🏋️‍ Docker image is heavier but with `99%` efficiency

## 1.0.0 - 2022-02-26

- Released last supported Selenium-based docker image

[v4.0.1]: https://github.com/tatoalo/pressReadMePlease/releases/tag/v4.0.1
[v4.0.0]: https://github.com/tatoalo/pressReadMePlease/releases/tag/v4.0.0
[v3.3.1]: https://github.com/tatoalo/pressReadMePlease/releases/tag/v3.3.1
[v3.3.0]: https://github.com/tatoalo/pressReadMePlease/releases/tag/v3.3.0
[v3.2.3]: https://github.com/tatoalo/pressReadMePlease/releases/tag/v3.2.3
[v3.2.2]: https://github.com/tatoalo/pressReadMePlease/releases/tag/v3.2.2
[v3.2.1]: https://github.com/tatoalo/pressReadMePlease/releases/tag/v3.2.1
[v3.2.0]: https://github.com/tatoalo/pressReadMePlease/releases/tag/v3.2.0
[v3.1.15]: https://github.com/tatoalo/pressReadMePlease/releases/tag/v3.1.15
[v3.1.14]: https://github.com/tatoalo/pressReadMePlease/releases/tag/v3.1.14
[v3.1.13]: https://github.com/tatoalo/pressReadMePlease/releases/tag/v3.1.13
[v3.1.12]: https://github.com/tatoalo/pressReadMePlease/releases/tag/v3.1.12
[v3.1.11]: https://github.com/tatoalo/pressReadMePlease/releases/tag/v3.1.11
[v3.1.10]: https://github.com/tatoalo/pressReadMePlease/releases/tag/v3.1.10
[v3.1.9]: https://github.com/tatoalo/pressReadMePlease/releases/tag/v3.1.9
[v3.1.8]: https://github.com/tatoalo/pressReadMePlease/releases/tag/v3.1.8
[v3.1.7]: https://github.com/tatoalo/pressReadMePlease/releases/tag/v3.1.7
[v3.1.6]: https://github.com/tatoalo/pressReadMePlease/releases/tag/v3.1.6
[v3.1.5]: https://github.com/tatoalo/pressReadMePlease/releases/tag/v3.1.5
[v3.1.4]: https://github.com/tatoalo/pressReadMePlease/releases/tag/v3.1.4
[v3.1.3]: https://github.com/tatoalo/pressReadMePlease/releases/tag/v3.1.3
[v3.1.2]: https://github.com/tatoalo/pressReadMePlease/releases/tag/v3.1.2
[v3.1.1]: https://github.com/tatoalo/pressReadMePlease/releases/tag/v3.1.1
[v3.1.0]: https://github.com/tatoalo/pressReadMePlease/releases/tag/v3.1.0
[v3.0.13]: https://github.com/tatoalo/pressReadMePlease/releases/tag/v3.0.13
[v3.0.12]: https://github.com/tatoalo/pressReadMePlease/releases/tag/v3.0.12
[v3.0.11]: https://github.com/tatoalo/pressReadMePlease/releases/tag/v3.0.11
[v3.0.10]: https://github.com/tatoalo/pressReadMePlease/releases/tag/v3.0.10
[v3.0.9]: https://github.com/tatoalo/pressReadMePlease/releases/tag/v3.0.9
[v3.0.8]: https://github.com/tatoalo/pressReadMePlease/releases/tag/v3.0.8
[v3.0.7]: https://github.com/tatoalo/pressReadMePlease/releases/tag/v3.0.7
[v3.0.6]: https://github.com/tatoalo/pressReadMePlease/releases/tag/v3.0.6
[v3.0.5]: https://github.com/tatoalo/pressReadMePlease/releases/tag/v3.0.5
[v3.0.4]: https://github.com/tatoalo/pressReadMePlease/releases/tag/v3.0.4
[v3.0.3]: https://github.com/tatoalo/pressReadMePlease/releases/tag/v3.0.3
[v3.0.2]: https://github.com/tatoalo/pressReadMePlease/releases/tag/v3.0.2
[v3.0.1]: https://github.com/tatoalo/pressReadMePlease/releases/tag/v3.0.1
[v3.0.0]: https://github.com/tatoalo/pressReadMePlease/releases/tag/v3.0.0
