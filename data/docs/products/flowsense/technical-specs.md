# FlowSense — Technical Specifications

## Deployment and hosting
- Deployment options: SaaS, on-premises for government utilities
- SaaS data regions: AWS Frankfurt (eu-central-1), AWS N. Virginia (us-east-1), AWS Singapore (ap-southeast-1)
- Customer data never leaves the selected region except for encrypted backups, which stay within the same jurisdiction.

## Interfaces
- REST API v2 (OpenAPI 3.1) at `https://api.veltrix.io/fls/v2`
- API rate limit: **1200 requests per minute per API key** (burst up to 120 requests per second)
- Webhooks with HMAC-SHA256 signatures
- SSO: SAML 2.0 and OpenID Connect; SCIM 2.0 provisioning on Professional and above

## Security
- Encryption at rest: AES-256; in transit: TLS 1.2+ (TLS 1.3 preferred)
- Penetration tested annually by an independent CREST-accredited firm
- Covered by ISO/IEC 27001:2022 and SOC 2 Type II reports

## Supported clients
- Browsers: latest two versions of Chrome, Edge, Firefox and Safari
- Minimum screen resolution: 1366 × 768

## Performance
- Processes 1-second pressure data from up to 40,000 meters
- Availability SLA: 99.5% monthly (Enterprise tier)
- RPO: 15 minutes · RTO: 4 hours
