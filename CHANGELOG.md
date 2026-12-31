# Changelog

## 1.14.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

## 1.13.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

## 1.12.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

## 1.11.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

## 1.10.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

## 1.9.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

## 1.8.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

## 1.7.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

## 1.6.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

## 1.5.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

## 1.4.0 — work-in-progress checkpoint

### Changed
- Updated Install page to fetch harnesses dynamically from API instead of hardcoded list
- Added loading and error states for harness fetching on Install page
- Harness icons mapped from API data via frontend constant
- Updated PLAN.md acceptance criteria for harness-matrix feature

Partial code published for continued development. Known issues: STATUS.md.

## 1.3.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

## 1.2.0 — work-in-progress checkpoint

### Added
- Harness database seeding with 7 supported AI coding tools (Claude Code, Codex CLI, Cursor, OpenCode, Google Antigravity CLI, GitHub Copilot, Pi)
- Capability comparison table on Harnesses page showing Agents/Skills/Commands support per harness
- Installation command display in comparison table

### Changed
- Enhanced Harnesses page with sortable comparison matrix alongside detailed cards
- Updated PLAN.md and feature-plan.json: harness-matrix now in_progress

Partial code published for continued development. Known issues: STATUS.md.

## 1.1.0 — 2026-10-31

### Completed
- Plugin catalog UI with search, filtering, pagination (PluginList component)
- Plugin detail view showing agents, skills, commands (PluginDetail component)
- Responsive design with loading/error/empty states
- Typed API client from backend routes
- All backend tests pass (16/16)
- All frontend tests pass (8/8)
- TypeScript typecheck passes
- Vite production build succeeds

### Fixed
- Backend test fixtures updated to match model schema
- Test database setup/teardown using async fixtures

## 1.0.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [1.0.0] - 2026-10-21

### Added
- Initial project skeleton with FastAPI backend and React frontend
- Plugin catalog API with CRUD operations (list, get, create, update, delete)
- Plugin catalog UI with search, filtering, pagination
- Plugin detail view showing agents, skills, commands
- Harness compatibility matrix with 7 supported harnesses
- Installation guide with step-by-step commands per harness
- Skills-only installation support (gh skill, npx skills)
- Docker Compose with backend, frontend, Keycloak, SQLite
- Health check endpoints
- Backend tests (pytest) for health, plugins, harnesses
- Frontend tests (vitest) for PluginList and App components
- OIDC authentication foundation with Keycloak realm export
- Demo mode for local development
- Comprehensive README with architecture diagram
- MIT License

### Infrastructure
- SQLite persistent storage with SQLAlchemy async
- Pydantic v2 schemas with validation
- TypeScript typed API client
- Vite + React 18 + TypeScript frontend
- ESLint + Vitest configuration
- Non-root Docker users
- Healthchecks for all services

## [Unreleased]

### Planned
- OIDC authentication implementation (login/logout, PKCE, role-based access)
- Admin UI for plugin management
- Plugin evaluation scoring integration
- Automated catalog sync from upstream wshobson/agents
- Webhook support for plugin updates
- Rate limiting and API keys
- PostgreSQL support for production
- Backup/restore CLI commands
