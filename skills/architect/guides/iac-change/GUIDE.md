---
name: iac-change
description: An infrastructure-as-code change in Terraform, OpenTofu, Pulumi, CloudFormation, Helm, or Kubernetes manifests. Drift before the change, the blast radius read from the plan, the cost delta, and a staged apply.
---

# Infrastructure-as-code changes

Read `references/iac-change-method.md`.

- Read the saved plan or the diff before you judge anything, and separate existing drift from the proposed change.
- An apply, or any command against a cloud account, goes through the `security` skill first and needs the user's go-ahead.
- A saved plan file can hold secret values. Do not paste it into output.
