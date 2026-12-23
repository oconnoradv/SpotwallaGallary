# Pre-release evidence

For each release, record the commit, tag, reviewer, date, and links to the
workflow run and other evidence in the release record. Never include secrets,
private map URLs, personal data, or sensitive scanner output in public records.
Investigate failures before release; record any approved exception with its
owner, rationale, risk, approval, and expiry or remediation date. Do not treat
an unreviewed finding as an approved exception.

- [ ] Confirm the tag, plugin version, and WordPress readme stable tag agree.
      Review the generated ZIP and checksum and install the ZIP on a disposable
      site. Confirm it activates and contains only intended files.
- [ ] Review the workflow results and security reports for the release commit,
      including Trivy, Semgrep, Gitleaks, Dependabot, and CodeQL. Investigate
      scanner failures as well as findings. The tag release gate remains
      authoritative; this checklist does not override it.
- [ ] Review direct and transitive dependencies, including build tools if added,
      against current advisories and support status. There are currently no
      bundled third-party dependencies or lockfiles; record changes to that
      assumption and commit appropriate lockfiles when dependencies are added.
      Trivy scans the repository, not the Semgrep environment installed in CI;
      review those tool dependencies separately.
- [ ] Review the supported WordPress and PHP versions against their current
      upstream security support. The declared PHP 7.4 minimum is end-of-life;
      document the compatibility and security decision for unsupported versions
      without silently changing the minimum. Test supported target versions on a
      disposable site and record versions and results.
- [ ] Run Plugin Check and the WordPress integration tests described in the
      README. Exercise installation, upgrade, activation, deactivation and the
      map, gallery, shortcode, and preview flows on a disposable site.
- [ ] Check keyboard focus and operation, labels and errors, narrow screens,
      contrast, and reduced motion in the admin UI. Record environments,
      results, and remaining accessibility limitations; do not claim
      certification.
- [ ] Review the external-service and privacy disclosures against actual browser
      requests, including SpotWalla embeds, and check that logs and evidence
      contain no credentials or private links.

Record checks that were not performed as unverified, with an owner and follow-up
or an explicitly approved exception. This checklist is a manual review aid, not
an automated publication gate or a compliance certification.
