# Defensive Web Configuration Checklist

Use this checklist only with supplied or explicitly authorized configuration evidence.

## Transport and TLS

- Is HTTPS the intended access path?
- Is the certificate reported as valid for the hostname and within its validity period?
- Are certificate chain and renewal ownership documented?
- Is HTTP redirection behavior known?

## Response headers

- `Strict-Transport-Security`: evaluate only after confirming HTTPS deployment and subdomain requirements.
- `Content-Security-Policy`: review directives in application context; avoid blindly applying a restrictive policy that breaks required resources.
- `X-Content-Type-Options`: check whether `nosniff` is appropriate.
- `Referrer-Policy`: review whether the policy limits unnecessary referrer disclosure.
- Framing controls: evaluate CSP `frame-ancestors` or equivalent protections against the application's embedding requirements.

## Cookies

- `Secure` where cookies should only travel over HTTPS.
- `HttpOnly` for cookies not intended to be read by client-side scripts.
- `SameSite` chosen according to legitimate cross-site flows.
- Scope and lifetime kept as narrow as the application supports.

## Reporting

Record the exact supplied evidence, hostname/path scope, observation date, expected application behavior, and any exceptions. A header checklist is not a full application security assessment.
