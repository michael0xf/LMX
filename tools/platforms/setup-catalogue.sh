#!/usr/bin/env bash
# One-time WSL/Linux publisher setup. No private key copies, shell tracing or generated keys.
set +x
set -euo pipefail
unset GH_DEBUG DEBUG
export GH_HOST=github.com GH_PROMPT_DISABLED=1
repo=michael0xf/LMX
envname=catalogue-release
secret=LMX_CATALOGUE_ED25519_PEM
api="repos/$repo/environments/$envname"
root=$(cd "$(dirname "$0")/../.." && pwd -P)
cd "$root"
die() { printf '%s\n' "$*" >&2; exit 1; }
key=${1:-$HOME/.config/lmx/LMX-Ed25519-private.pem}
[[ $# -le 1 && $key = /* && -f $key && ! -L $key ]] ||
    die 'Provide the absolute path of the LMX release PEM outside the checkout.'
key=$(realpath -e -- "$key")
[[ $key != "$root/"* ]] || die 'Do not put a publisher key in the checkout.'
publisher=ac51a78ead6e5c8cd45366c95fdc9da6e7f3526bbdeea9abf03d3de379eaefae
[[ $(cat lmx-dev/libraries/install/modules.pub) == "$publisher" ]] || die 'Unexpected project public key.'
# Compare the complete Ed25519 SubjectPublicKeyInfo. Never print private bytes.
actual=$(openssl pkey -in "$key" -passin pass: -pubout -outform DER | od -An -tx1 -v | tr -d ' \n') ||
    die 'Cannot use this PEM noninteractively. Do not supply a password in chat.'
[[ $actual == "302a300506032b6570032100$publisher" ]] || die 'Key mismatch. Nothing uploaded.'
echo 'Public key matches the LMX release key.'
gh auth status --hostname github.com >/dev/null 2>&1 || die 'Sign in to GitHub CLI on this host first.'
remote=$(gh api "repos/$repo/commits/main" --jq .sha)
[[ $(git rev-parse HEAD) == "$remote" ]] || die 'Update to the reviewed main revision before setup.'
git diff --quiet HEAD -- tools/platforms/setup-catalogue.sh .github/workflows/ lmx-dev/libraries/install/modules.pub ||
    die 'Unexpected local workflow or setup changes.'
# Never broaden an existing protection policy or silently replace a secret.
envs=$(gh api --paginate "repos/$repo/environments?per_page=100" --jq '.environments[].name')
if ! grep -Fxq "$envname" <<<"$envs"; then
    printf '%s\n' '{"deployment_branch_policy":{"protected_branches":false,"custom_branch_policies":true}}' |
        gh api --method PUT "$api" --input - --silent
fi
[[ $(gh api "$api" --jq '.deployment_branch_policy.custom_branch_policies') == true ]] ||
    die 'Existing environment has a different protection policy. Leave it unchanged.'
branches="$api/deployment-branch-policies"
if [[ $(gh api "$branches" --jq .total_count) == 0 ]]; then
    gh api --method POST "$branches" -f name=main -f type=branch --silent
fi
[[ $(gh api "$branches" --jq '.total_count == 1 and .branch_policies[0].name == "main" and .branch_policies[0].type == "branch"') == true ]] ||
    die 'Expected only the main branch, no tags or additional branches.'
names=$(gh secret list --repo "$repo" --env "$envname" --json name --jq '.[].name')
if ! grep -Fxq "$secret" <<<"$names"; then
    gh secret set "$secret" --repo "$repo" --env "$envname" < "$key"
else
    echo 'Existing secret preserved. The signing job will verify its public key.'
fi
# Keep catalogue publishing manual during development.
# gh variable set LMX_CATALOGUE_AUTO --repo "$repo" --body 1
gh workflow run module-catalogue.yml --repo "$repo" --ref main
echo 'Started module-catalogue.yml. Verify the resulting public signature and commit.'
