# Reporting a security concern

If GitHub offers **Report a vulnerability** under the repository Security tab,
use it for sensitive findings. Otherwise open an issue asking the maintainer
for a private channel. Keep the details out of the public issue.

In the private report, identify the affected commit, tool versions, expected
behavior and observed impact. Use synthetic circuit data and redact local
paths, credentials and private design files from logs.

## Workflow review

From the repository root with Python 3 and PyYAML installed, run
`python -B -m unittest test_pins` and `python -B check_pins.py`.
The [checker](check_pins.py) examines job and step uses in workflow files.
It expects full commit IDs for external actions and SHA-256 digests for
Docker actions. Local paths remain part of the checked-out revision.

Review the upstream changes and verify the commit belongs to the intended
repository before adopting a new pin. The check validates reference format
only. It does not inspect nested actions or packages installed by shell steps.
