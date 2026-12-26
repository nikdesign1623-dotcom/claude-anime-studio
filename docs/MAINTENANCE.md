# Maintenance

Before updating, back up private project manifests and workflows. Review git status, release notes and diffs; update a clean checkout using git pull --ff-only. Keep dependency environments separate and record exact tested versions. Re-run validation and a pilot after changes. Roll back using a separate checkout of a known working commit. To uninstall, remove only the studio checkout after verifying its path; never delete private projects, shared models or external environments automatically. No automatic updater or uninstaller is implemented.
