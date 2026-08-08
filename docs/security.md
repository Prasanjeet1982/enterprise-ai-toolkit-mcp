# Security & Governance Specification

Enterprise AI Toolkit MCP is built with zero-trust security principles designed for BFSI, healthcare, and regulated enterprise environments.

## Security Guards

### 1. SQL Injection & Read-Only Guard (`SQLGuard`)
- Enforces strict read-only execution mode by default.
- Rejects SQL containing `DROP`, `DELETE`, `TRUNCATE`, `ALTER`, `UPDATE`, `INSERT`, `EXEC`, `GRANT`, `REVOKE`.
- Blocks multi-statement execution containing semicolons.
- Flags unrestricted `SELECT` queries without `WHERE` or `LIMIT` clauses.

### 2. Prompt Injection Guard (`PromptGuard`)
- Scans input prompts using regex pattern matching and threat heuristic models.
- Detects instruction overrides ("ignore previous instructions"), system prompt leaks, DAN jailbreaks, and exfiltration attempts.
- Scores prompt token efficiency and assigns risk levels (`LOW`, `MEDIUM`, `HIGH`).

### 3. Path Traversal & File Guard (`InputValidator`)
- Sanitizes file paths using normalized canonical paths.
- Rejects path traversal attempts containing `..` or system root directories (`/etc`, `/sys`).
- Enforces strict maximum file upload limits (10 MB default) to prevent denial of service.

### 4. Audit Logging & Compliance (`AuditLogger`)
- Captures all high-risk operations in structured JSON format with timestamps, request ID, user context, and status.
- Zero raw secret/key logging policy.
