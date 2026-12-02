<!-- SPDX-License-Identifier: GPL-2.0-only -->

# Publication and privacy boundary

The public workspace is an allowlisted derivative of the private engineering environment, not a copy of its files or Git metadata. Never copy the private workspace recursively into a public repository.

Publish only reviewed project-authored documentation, redistributable source, reproducible recipes, safe examples, and evidence cleared for disclosure. Preserve third-party notices, license terms and attribution. Translate eligible Serbian prose into natural US technical English without changing meaning, qualifications, numeric values, code identifiers, commands or evidence. Do not translate license texts or raw evidence as if the translation were the original. Existing source and evidence identities stay intact; translated or redacted material must be identified as such.

Exclude credentials, tokens, passwords, keys, session identifiers, personal records, private chats, device IDs, private network and service details, private filesystem paths, confidential logs, unreviewed dumps, private library contents, and unlicensed artifacts. Replace necessary local configuration with neutral examples. Never include a secret in an exclusion report. Necessary public provenance and lawful author attribution are not the same as private personal information.

Review candidate text and filenames with automated checks and human inspection. Automated scanning is not proof that no sensitive material exists. Review links and dependencies, confirm licensing, and test onboarding from a fresh checkout. Examine the actual proposed Git diff, not just a staging directory. Do not publish a draft or expose unpublished checkpoint state merely because it exists.

The original project publishes reviewed chronological outcomes in windows of twenty significant checkpoints, independently of technical HOLD closure. Keep public state, README, reports and qualification scopes consistent with the chosen publication revision. The maintainer explicitly approves and executes publication; no autonomous push.
