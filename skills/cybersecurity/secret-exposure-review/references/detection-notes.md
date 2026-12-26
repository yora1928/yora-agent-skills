# Secret Detection Notes

This reference supports local, authorized repository review. It is not a credential validation guide.

## Candidate categories

- Provider/API token-like strings with recognizable prefixes.
- Private-key block headers.
- Password or token assignments in configuration files.
- High-entropy strings adjacent to sensitive variable names.
- Credentials embedded in URLs.

## Review rules

1. Treat matches as candidates, not confirmed active secrets.
2. Inspect only enough surrounding context to reduce false positives.
3. Mask the value before reporting. Prefer showing a short prefix and suffix only when safe; otherwise report `[REDACTED]`.
4. Never send candidate values to provider APIs or external scanning services.
5. If a real credential may have been committed, recommend owner-led revocation/rotation. Removing it from the latest file does not necessarily remove it from Git history or copies.
6. Avoid storing the raw value in temporary reports, screenshots, or terminal transcripts.

## Common false positives

- Example values such as `YOUR_API_KEY` or `REPLACE_ME`.
- Test fixtures and documentation examples.
- Public identifiers that resemble tokens.
- Random hashes that are not credentials.

A finding should include a category and confidence level, not an unsupported assertion that the credential is live.
