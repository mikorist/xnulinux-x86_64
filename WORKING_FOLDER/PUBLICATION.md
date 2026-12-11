<!-- SPDX-License-Identifier: GPL-2.0-only -->

# Publication and privacy boundary

The public workspace is an allowlisted derivative of the private engineering environment, not a copy of its files or Git metadata. Never copy the private workspace recursively into a public repository.

Publish only reviewed project-authored documentation, redistributable source, reproducible recipes, safe examples, and evidence cleared for disclosure. Preserve third-party notices, license terms and attribution. Translate eligible Serbian prose into natural US technical English without changing meaning, qualifications, numeric values, code identifiers, commands or evidence. Do not translate license texts or raw evidence as if the translation were the original. Existing source and evidence identities stay intact; translated or redacted material must be identified as such.

Exclude credentials, tokens, passwords, keys, session identifiers, personal records, private chats, device IDs, private network and service details, private filesystem paths, confidential logs, unreviewed dumps, private library contents, and unlicensed artifacts. Replace necessary local configuration with neutral examples. Never include a secret in an exclusion report. Necessary public provenance and lawful author attribution are not the same as private personal information.

Review candidate text and filenames with automated checks and human inspection. Automated scanning is not proof that no sensitive material exists. Review links and dependencies, confirm licensing, and test onboarding from a fresh checkout. Examine the actual proposed Git diff, not just a staging directory. Do not publish a draft or expose unpublished checkpoint state merely because it exists.

For commits created by an agent, set and verify both Git author and committer as `XNULINUX development agent <agent@xnulinux.invalid>` through repository-local settings or per-command `git -c` options, accounting for environment overrides. Preserve an existing author's attribution when carrying their commit. Record owner review and push separately. Do not rewrite published history or substitute the owner's identity for the agent.

During current DP361 development, publish after ten distinct significant verified results, independently of the historical twenty-checkpoint technical review. Keep public state, README, reports and qualification scopes consistent with the chosen publication revision. The maintainer explicitly approves and executes publication; no autonomous push.

## License boundaries inside WORKING_FOLDER

Apply [What We Distribute](../LICENSES/README.md#what-we-distribute) to every file and every nested archive member. Preserve source provenance, notices and corresponding-source obligations. An external Apple root cannot enter the public staging directory or Git history. Check the reachable commits from the independently reviewed public base, including files added and later removed. Write private receipts and any test media outside the publication tree. [Working-folder licensing guide](LICENSING.md)

Advance only the verified public result prefix after owner push. Track production deployment verification separately from public source publication.

Production verification covers both source identities: the kernel manifest and its source commit, plus the exact reviewed website source revision or file hashes and the resulting build fingerprint. Use matching build inputs when comparing fingerprints. Confirm that the normal systemd site build completed successfully, then check the served summary and important pages, including the homepage, current report and Handbook, for the expected content. HTTP 200 and a recent kernel manifest do not establish that the website generator was updated. Follow the existing [website deployment instructions](https://github.com/mikorist/xnulinux-website#production-updates).
