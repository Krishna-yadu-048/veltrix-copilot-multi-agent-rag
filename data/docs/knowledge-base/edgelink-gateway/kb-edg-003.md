# KB-EDG-003: Dashboards in EdgeLink Gateway load slowly

| Field | Value |
|---|---|
| Article ID | KB-EDG-003 |
| Product | EdgeLink Gateway |
| Applies to | Versions 4.0 and later |
| Author | Maria Miller |
| Last reviewed | 01 May 2026 |
| Audience | Customers and Support Engineers |


## Symptoms
Dashboards take more than 10 seconds to load or show spinning widgets.

## Likely causes
1. Widgets query raw data over long date ranges instead of rollups
2. Too many widgets (more than 40) on one dashboard
3. Browser extensions interfering with WebSocket connections

## Resolution
1. Switch widgets to use hourly or daily rollups for ranges longer than 7 days.
2. Split large dashboards into tabs.
3. Test in a private browser window to rule out extensions.
4. Use the Performance panel (Ctrl+Shift+P) to identify the slowest widget.

## Escalation
If the steps above do not resolve the issue, open a ticket at support@veltrix.io with the tenant ID, affected device/user IDs, timestamps (UTC) and screenshots. Enterprise customers can call the 24x7 hotline for Priority 1 issues.
