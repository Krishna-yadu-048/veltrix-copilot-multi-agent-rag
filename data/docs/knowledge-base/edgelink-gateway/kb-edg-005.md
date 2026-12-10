# KB-EDG-005: Devices or data sources appear offline in EdgeLink Gateway

| Field | Value |
|---|---|
| Article ID | KB-EDG-005 |
| Product | EdgeLink Gateway |
| Applies to | Versions 4.0 and later |
| Author | Fathima Banerjee |
| Last reviewed | 01 Jan 2026 |
| Audience | Customers and Support Engineers |


## Symptoms
Devices show a grey 'Offline' badge and no new data arrives for more than 10 minutes.

## Likely causes
1. Outbound port 8883 (MQTT over TLS) is blocked by the site firewall
2. The device certificate has expired (certificates are valid for 365 days)
3. The gateway clock has drifted by more than 5 minutes, causing TLS failures

## Resolution
1. Check the device's last-seen timestamp under Devices > Details.
2. From the site network, run `openssl s_client -connect mqtt.veltrix.io:8883` to confirm the port is reachable.
3. Renew the certificate via Devices > Certificates > Renew, or with `vxctl cert renew <device-id>`.
4. Ensure NTP is enabled on the gateway (Settings > Time > NTP server: time.veltrix.io).
5. Restart the connector service and confirm data resumes within 2 minutes.

## Escalation
If the steps above do not resolve the issue, open a ticket at support@veltrix.io with the tenant ID, affected device/user IDs, timestamps (UTC) and screenshots. Enterprise customers can call the 24x7 hotline for Priority 1 issues.
