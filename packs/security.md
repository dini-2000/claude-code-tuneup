# Security

Application security, code audits, fuzzing and smart contracts: 67 skills in 4 packs. `./setup.sh --pack=security` adds them all to the essentials, and each pack below can go on its own. [All packs](README.md)

## Application and cloud security

`./setup.sh --pack=security/appsec` adds 19 skills: hardening, pen tests, secrets, supply chain and detection.

| Skill | What it does |
|---|---|
| [`agentic-actions-auditor`](../skills/agentic-actions-auditor/SKILL.md) | Audits GitHub Actions workflows for security vulnerabilities in AI agent integrations including Claude Code Action, Gemini CLI, OpenAI Codex, and GitHub AI... |
| [`ai-security`](../skills/ai-security/SKILL.md) | Use when assessing AI/ML systems for prompt injection, jailbreak vulnerabilities, model inversion risk, data poisoning exposure, or agent tool abuse. |
| [`burpsuite-project-parser`](../skills/burpsuite-project-parser/SKILL.md) | Searches and explores Burp Suite project files (.burp) from the command line. |
| [`cloud-security`](../skills/cloud-security/SKILL.md) | Use when assessing cloud infrastructure for security misconfigurations, IAM privilege escalation paths, S3 public exposure, open security group rules, or IaC... |
| [`dependency-auditor`](../skills/dependency-auditor/SKILL.md) | Audit and manage dependencies across multi-language projects. |
| [`env-secrets-manager`](../skills/env-secrets-manager/SKILL.md) | Manage environment-variable hygiene and secrets safety across local development and production. |
| [`firebase-apk-scanner`](../skills/firebase-apk-scanner/SKILL.md) | Scans Android APKs for Firebase security misconfigurations including open databases, storage buckets, authentication issues, and exposed cloud functions. |
| [`red-team`](../skills/red-team/SKILL.md) | Use when planning or executing authorized red team engagements, attack path analysis, or offensive security simulations. |
| [`secrets-vault-manager`](../skills/secrets-vault-manager/SKILL.md) | Use when the user asks to set up secret management infrastructure, integrate HashiCorp Vault, configure cloud secret stores (AWS Secrets Manager, Azure Key... |
| [`security-and-hardening`](../skills/security-and-hardening/SKILL.md) | Hardens code against vulnerabilities. |
| [`security-guidance`](../skills/security-guidance/SKILL.md) | PreToolUse security-anti-pattern hook for Claude Code. |
| [`security-pen-testing`](../skills/security-pen-testing/SKILL.md) | Use when the user asks to perform security audits, penetration testing, vulnerability scanning, OWASP Top 10 checks, or offensive security assessments. |
| [`senior-secops`](../skills/senior-secops/SKILL.md) | Senior SecOps engineer skill for application security, vulnerability management, compliance verification, and secure development practices. |
| [`senior-security`](../skills/senior-security/SKILL.md) | Use when the user asks for STRIDE threat modeling, DREAD risk scoring, data-flow-diagram threat analysis, or a quick secret scan — or when a security request... |
| [`skill-security-auditor`](../skills/skill-security-auditor/SKILL.md) | Security audit and vulnerability scanner for AI agent skills before installation. |
| [`supply-chain-risk-auditor`](../skills/supply-chain-risk-auditor/SKILL.md) | Audits a project's dependencies for supply-chain risk: version-matched advisories for direct dependencies and the full lockfile tree, abandoned or archived... |
| [`threat-detection`](../skills/threat-detection/SKILL.md) | Use when hunting for threats in an environment, analyzing IOCs, or detecting behavioral anomalies in telemetry. |
| [`vulnerability-triage-brocards`](../skills/vulnerability-triage-brocards/SKILL.md) | This skill should be used when the user asks to "triage a vulnerability report", "assess a CVE", "evaluate a bug bounty submission", "decide if a finding is... |
| [`yara-rule-authoring`](../skills/yara-rule-authoring/SKILL.md) | Guides authoring of high-quality YARA-X detection rules for malware identification. |

## Code audits and static analysis

`./setup.sh --pack=security/code-audit` adds 25 skills: CodeQL, Semgrep, variant analysis and audit triage.

| Skill | What it does |
|---|---|
| [`audit-augmentation`](../skills/audit-augmentation/SKILL.md) | Augments Trailmark code graphs with external audit findings from SARIF static analysis results, weAudit annotation files, and version-gated Trailmark 0.4.x... |
| [`codeql`](../skills/codeql/SKILL.md) | Scans a codebase for security vulnerabilities using CodeQL's interprocedural data flow and taint tracking analysis. |
| [`constant-time-analysis`](../skills/constant-time-analysis/SKILL.md) | Detects timing side-channel vulnerabilities in cryptographic code. |
| [`differential-review`](../skills/differential-review/SKILL.md) | Performs security-focused differential review of code changes. |
| [`dimensional-analysis`](../skills/dimensional-analysis/SKILL.md) | Audits code for unit and decimal-scaling bugs and annotates it with dimensional comments recording the units of each value. |
| [`dwarf-expert`](../skills/dwarf-expert/SKILL.md) | Analyzes DWARF debug information in compiled binaries. |
| [`entry-point-analyzer`](../skills/entry-point-analyzer/SKILL.md) | Analyzes smart contract codebases to identify state-changing entry points for security auditing. |
| [`fp-check`](../skills/fp-check/SKILL.md) | Systematically verifies suspected security bugs to eliminate false positives, producing a TRUE POSITIVE or FALSE POSITIVE verdict with documented evidence for... |
| [`genotoxic`](../skills/genotoxic/SKILL.md) | Graph-informed mutation testing triage. |
| [`graph-evolution`](../skills/graph-evolution/SKILL.md) | Compares Trailmark code graphs at two source code snapshots (git commits, tags, or directories) to surface security-relevant structural changes. |
| [`guidelines-advisor`](../skills/guidelines-advisor/SKILL.md) | Smart contract development advisor based on Trail of Bits' best practices. |
| [`mermaid-to-proverif`](../skills/mermaid-to-proverif/SKILL.md) | Translates Mermaid sequenceDiagrams describing cryptographic protocols into ProVerif formal verification models (.pv files). |
| [`post-patch-validation`](../skills/post-patch-validation/SKILL.md) | Validates security patches with reproducible baseline-versus-patched evidence, including original exploits, root-cause variants, behavior preservation... |
| [`sarif-parsing`](../skills/sarif-parsing/SKILL.md) | Parses and processes SARIF files from static analysis tools like CodeQL, Semgrep, or other scanners. |
| [`semgrep`](../skills/semgrep/SKILL.md) | Runs a Semgrep security scan over a codebase: detects languages, selects rulesets, presents the plan for explicit approval, then runs every approved ruleset... |
| [`semgrep-rule-creator`](../skills/semgrep-rule-creator/SKILL.md) | Creates custom Semgrep rules for detecting security vulnerabilities, bug patterns, and code patterns. |
| [`sharp-edges`](../skills/sharp-edges/SKILL.md) | Identifies error-prone APIs, dangerous configurations, and footgun designs that enable security mistakes. |
| [`trailmark`](../skills/trailmark/SKILL.md) | Builds and queries multi-language source and binary code graphs for security analysis. |
| [`trailmark-finding-triage`](../skills/trailmark-finding-triage/SKILL.md) | Performs graph-assisted triage of a single security finding, SARIF result, weAudit annotation, suspicious function, or report excerpt using Trailmark... |
| [`trailmark-review-gate`](../skills/trailmark-review-gate/SKILL.md) | Runs a Trailmark structural review gate over a branch, pull request, fix commit, release diff, or git ref range to detect new entrypoints, new tainted paths... |
| [`trailmark-structural`](../skills/trailmark-structural/SKILL.md) | Runs full Trailmark structural analysis by building a graph, running `preanalysis()`, and reporting hotspots, taint, blast radius, privilege boundaries, attack... |
| [`trailmark-summary`](../skills/trailmark-summary/SKILL.md) | Runs a Trailmark summary analysis on a codebase. |
| [`trailmark-variant-neighborhood`](../skills/trailmark-variant-neighborhood/SKILL.md) | Expands one confirmed or suspected vulnerability into a Trailmark graph neighborhood of variant candidates by finding sibling functions, shared callers and... |
| [`variant-analysis`](../skills/variant-analysis/SKILL.md) | Hunts for the other instances of a bug already found — the variants of one root cause across a codebase. |
| [`vector-forge`](../skills/vector-forge/SKILL.md) | Mutation-driven test vector generation. |

## Fuzzing and sanitizers

`./setup.sh --pack=security/fuzzing` adds 14 skills: AFL++, libFuzzer, cargo-fuzz, harnesses and coverage.

| Skill | What it does |
|---|---|
| [`address-sanitizer`](../skills/address-sanitizer/SKILL.md) | Builds and runs code under AddressSanitizer to catch buffer overflows, use-after-free, and other memory errors during fuzzing or tests. |
| [`aflpp`](../skills/aflpp/SKILL.md) | Sets up and runs AFL++ for multi-core fuzzing of C/C++ projects built with afl-clang-fast or afl-gcc-fast. |
| [`atheris`](../skills/atheris/SKILL.md) | Sets up and runs Atheris, the coverage-guided Python fuzzer built on libFuzzer. |
| [`cargo-fuzz`](../skills/cargo-fuzz/SKILL.md) | Sets up and runs cargo-fuzz, the standard fuzzing tool for Cargo-based Rust projects. |
| [`constant-time-testing`](../skills/constant-time-testing/SKILL.md) | Measures timing side channels in cryptographic implementations by running them, using dudect for statistical analysis and Timecop over Valgrind for dynamic... |
| [`coverage-analysis`](../skills/coverage-analysis/SKILL.md) | Measures and interprets what a fuzzing campaign actually reaches, using llvm-cov, lcov, or a fuzzer's own coverage output. |
| [`fuzzing-dictionary`](../skills/fuzzing-dictionary/SKILL.md) | Builds and applies fuzzing dictionaries so a fuzzer can produce the keywords, magic bytes, and tokens a target expects. |
| [`fuzzing-obstacles`](../skills/fuzzing-obstacles/SKILL.md) | Patches past the barriers that stop a fuzzer making progress — checksum and hash verification, magic-value validation, time-based seeds, and other... |
| [`harness-writing`](../skills/harness-writing/SKILL.md) | Designs and improves fuzzing harnesses for C/C++ and Rust. |
| [`libafl`](../skills/libafl/SKILL.md) | Builds custom fuzzers with LibAFL, the modular Rust fuzzing library. |
| [`libfuzzer`](../skills/libfuzzer/SKILL.md) | Sets up and runs libFuzzer, the coverage-guided fuzzer built into LLVM, on C/C++ code that compiles with Clang. |
| [`ossfuzz`](../skills/ossfuzz/SKILL.md) | Enrolls a project in OSS-Fuzz, Google's free continuous fuzzing service for open source, and drives it locally. |
| [`ruzzy`](../skills/ruzzy/SKILL.md) | Sets up and runs Ruzzy, Trail of Bits' coverage-guided Ruby fuzzer and the only production-ready one for the language. |
| [`wycheproof`](../skills/wycheproof/SKILL.md) | Validates cryptographic implementations against Project Wycheproof's test vectors, which encode known attacks and edge cases across AES, RSA, ECDSA, ECDH, and... |

## Smart contracts and blockchains

`./setup.sh --pack=security/blockchain` adds 9 skills: vulnerability scanners for six chains and token checks.

| Skill | What it does |
|---|---|
| [`algorand-vulnerability-scanner`](../skills/algorand-vulnerability-scanner/SKILL.md) | Scans Algorand smart contracts for 11 common vulnerabilities including rekeying attacks, unchecked transaction fees, missing field validations, and access... |
| [`cairo-vulnerability-scanner`](../skills/cairo-vulnerability-scanner/SKILL.md) | Scans Cairo/StarkNet smart contracts for 6 critical vulnerabilities including felt252 arithmetic overflow, L1-L2 messaging issues, address conversion problems... |
| [`cosmos-vulnerability-scanner`](../skills/cosmos-vulnerability-scanner/SKILL.md) | Scans Cosmos SDK blockchain modules and CosmWasm contracts for consensus-critical vulnerabilities — chain halts, fund loss, state divergence. |
| [`crypto-protocol-diagram`](../skills/crypto-protocol-diagram/SKILL.md) | Extracts protocol message flow from source code, RFCs, academic papers, pseudocode, informal prose, ProVerif (.pv), or Tamarin (.spthy) models and generates... |
| [`secure-workflow-guide`](../skills/secure-workflow-guide/SKILL.md) | Guides through Trail of Bits' 5-step secure development workflow. |
| [`solana-vulnerability-scanner`](../skills/solana-vulnerability-scanner/SKILL.md) | Scans Solana programs for 6 critical vulnerabilities including arbitrary CPI, improper PDA validation, missing signer/ownership checks, and sysvar spoofing. |
| [`substrate-vulnerability-scanner`](../skills/substrate-vulnerability-scanner/SKILL.md) | Scans Substrate/Polkadot pallets for 7 critical vulnerabilities including arithmetic overflow, panic DoS, incorrect weights, and bad origin checks. |
| [`token-integration-analyzer`](../skills/token-integration-analyzer/SKILL.md) | Token integration and implementation analyzer based on Trail of Bits' token integration checklist. |
| [`ton-vulnerability-scanner`](../skills/ton-vulnerability-scanner/SKILL.md) | Scans TON (The Open Network) smart contracts for 3 critical vulnerabilities including integer-as-boolean misuse, fake Jetton contracts, and forward TON without... |
