# Making a private repo public

A public repo exposes its whole history, not only the current files.

## Before

1. **Scan the history for secrets,** every branch and tag, not only the head. Run the scanner locally. Do not test a credential to see whether it works.
2. **Look beyond the files:** issues, pull requests and their comments, discussions, wiki, releases and their assets, Actions logs and artifacts, and the description and topics. They all become public.
3. **Look for what is not a secret but is private:** internal hostnames, customer names, real emails in fixtures, paths with user names, internal ticket links.
4. **Check the licenses** of everything vendored, and add your own license.

## If a secret was ever committed

Removing the file in a new commit does not remove it. Revoke the credential and issue a new one first, and check how it was used. Then choose:

- **A new repo from the clean tree,** with no history. This is the safe default.
- **A rewritten history.** Old clones, forks, and cached views keep the secret, so the revocation is still what protects you.

## Before opening

- Turn on secret scanning and push protection.
- Review the workflows as an outsider would use them: what runs on a pull request from a fork, with which token and which secrets (`../guides/wrdn-gha-workflows/GUIDE.md`).
- Set the branch protection and decide who can approve workflow runs from first-time contributors.
- Add a `SECURITY.md` that says how to report a vulnerability.

Report what you scanned, with which tool, and what you could not inspect.

---
Written for mstack. Trail of Bits publishes a fuller `open-sourcing` skill under CC BY-SA 4.0; nothing is copied from it. See `../THIRD_PARTY.md`.
