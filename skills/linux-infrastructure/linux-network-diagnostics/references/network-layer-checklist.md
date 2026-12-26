# Linux Network Layer Checklist

1. **Interface:** address, link state, and packet/error counters.
2. **Route:** default route, specific route, selected interface, and source address.
3. **Resolver:** configured resolver, search domains, and lookup result.
4. **Local service:** expected listening address/port and process ownership when permitted.
5. **Path:** distinguish local failure, gateway failure, DNS failure, and remote service failure.
6. **Namespace:** identify container/VM boundaries, NAT, and provider-side restrictions.

A failed ICMP probe alone does not establish that a service is unreachable. Prefer a test appropriate to the affected protocol, and obtain approval before making network changes.
