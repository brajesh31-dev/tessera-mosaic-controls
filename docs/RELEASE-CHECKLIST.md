# Release checklist

The final release workflow is intentionally added only after the complete catalogue and browser gates are verified.

1. Confirm 169 unique component tags and 338 unique source WebPs with exact embedded byte matching.
2. Run source registration and asset tests; check all JavaScript and Python syntax.
3. Run six Chromium configurations (930/390/320px × normal/reduced motion) and live interaction smoke checks.
4. Generate 170 package directories in release mode. Pack, install all archives offline and compare original source bytes.
5. Confirm zero runtime dependencies in package manifests.
6. Publish the exact archives to GitHub Packages only; verify each SHA512 registry integrity.
7. Create immutable v0.1.0 with 170 tarballs and SHA256SUMS, and verify tag, release asset count and status.
8. Confirm GitHub Pages, default branch main, repository description, documentation and topics.

Never overwrite a published version, claim an unverified release or bypass account controls.
