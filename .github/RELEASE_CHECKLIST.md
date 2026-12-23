# Pre-release evidence

Use this checklist for each release alongside the existing automated gates.
The shared guidance revision reviewed for this checklist is
`26964554e8953ce5f6d16a61820839c60d10c196`. Update that reference only after
reviewing a newer revision. Applicable profiles are WordPress/PHP and web UI;
reassess whether other profiles apply for each release.

Store evidence in an appropriately protected location. Identify the source
commit, tag, artifact and checksum, supported and tested environments,
reviewers, release owner, date, and links to workflow runs. Describe scope,
excluded items, assumed host protections, and the difference between mocked
tests and tests on a real disposable WordPress site. Never publish credentials,
private map URLs, personal data, sensitive scan results, or private logs.

Record a separate **Pass**, **Fail**, or **N/A** result for every applicable
check below. Include its scope, findings, evidence, method and tool versions,
and date; explain every N/A. A missing tool, inaccessible data, unsupported
component, or unperformed check is not N/A or a pass. For scans record
advisory sources and data dates, exclusions, incomplete results, and the
disposition of findings. Document exceptions with risk, mitigation, owner,
approver, approval date, and expiry. The release owner records the decision,
remaining failures, accepted risks, and evidence retention location; an
exception does not turn a failure into a pass.

## General checks

- [ ] **Scope and review:** Review the release changes, entry points, trust
      boundaries, sensitive data, supported environments, dependencies, and
      applicable licensing, privacy, and project obligations.
- [ ] **Build and behavior:** Build the candidate and verify it matches the
      intended revision. Run relevant automated and manual success and failure
      tests; record untested paths and environment versions.
- [ ] **Secure design:** Review authorization, validation, escaping, database
      access, errors, logging, external interactions, and data protection.
      Select relevant [OWASP ASVS 5.0.0](https://github.com/OWASP/ASVS/tree/v5.0.0/5.0/docs_en)
      guidance based on the change and its risks, without claiming conformance.
- [ ] **Project dependencies:** Inventory and check direct and transitive
      production and build dependencies against current advisories and licenses.
      There are no bundled third-party dependencies or lockfiles today; verify
      that assumption and review lockfiles and vendored components if added.
      Trivy scans the repository, not the Semgrep environment installed in CI;
      audit that resolved environment separately and record any coverage gap.
- [ ] **Runtime and host:** Record versions, support status, security advisories,
      and owners for applicable PHP, WordPress, database, extensions, OS, and
      build/test tools. Review upstream support and security servicing separately
      from project dependencies. PHP 8.4 is the declared compatibility minimum;
      check its current upstream lifecycle at each release. Syntax checks alone
      do not establish that deployed runtimes are supported or patched.
- [ ] **Secrets:** Review the workflow's source and history scans and their
      exclusions; scan the actual distributable separately. Investigate scanner
      errors and findings, revoke or rotate exposed credentials as appropriate,
      and keep secret values out of evidence.
- [ ] **AI-assisted changes:** If assistants were used, a human reviews their
      changes, dependencies, security-sensitive behavior, tests, and data
      handling; record available tool identity, version, and limitations.
      Otherwise record why this check is N/A.
- [ ] **Distribution and response:** Verify version metadata, intended ZIP
      contents, checksum, release permissions, notices, provenance, installation,
      upgrade, rollback and update instructions. Review third-party assets and
      the private vulnerability reporting route and post-release owner. Separate
      reproducibility evidence from a list of build inputs.
- [ ] **Privacy and diagnostics:** Review actual external requests, disclosures,
      consent needs, retention and deletion, scoped credentials, and handling of
      logs and support captures. Obtain user review and consent before sending
      diagnostics; protect or dispose of sensitive captures appropriately.
- [ ] **Safe testing and data:** Use isolated sites and synthetic data; back up
      before state-changing tests. Check upgrade, restoration, retention,
      deletion and failure behavior, and remove temporary access and test data.
- [ ] **Operations:** Review applicable access separation, resource limits,
      failure cleanup, external destinations and offline assumptions. Distinguish
      verified controls from assumptions about WordPress and SpotWalla.

## WordPress/PHP checks

- [ ] Record tested and supported PHP, WordPress, database, and extension
      versions; inspect dependency manifests, lockfiles, audit sources and gaps.
- [ ] Review privileged actions for capability and nonce checks, prepared SQL,
      input validation, output escaping, credential handling and WordPress APIs.
- [ ] On a disposable site, exercise installation, activation, upgrade,
      deactivation, uninstall, applicable multisite behavior, backups and
      restore; verify retention choices and user-owned data.
- [ ] Inspect and install the actual ZIP, confirm metadata and localization,
      and run Plugin Check before WordPress.org submission. Run the integration
      tests and map, gallery, shortcode and preview checks in the README.

## Web UI checks

Use [WCAG 2.2 Level AA](https://www.w3.org/TR/WCAG22/) as the review target;
this checklist does not establish conformance.

- [ ] Review applicable accessibility criteria using automated and manual
      checks, including keyboard, visible focus, screen reader, labels, semantics,
      contrast, errors, non-color cues, and reduced motion. Record pages and
      states, browser and assistive-technology versions, findings, and criteria
      not assessed.
- [ ] Test narrow and supported viewports, orientation, zoom, text resizing,
      and reflow for clipping, overlap and usable controls and feedback.
- [ ] Check client-side data exposure and browser security behavior, including
      representative success and failure flows, untrusted input and output,
      and server-side authorization.

The tag release gate remains authoritative; this checklist cannot override it.
Manual review and evidence do not certify compliance or replace those gates.
