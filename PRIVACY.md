# Privacy Policy — Grok Build Usage Tracker & Badge

**Last updated:** December 28, 2026

Grok Build Usage Tracker & Badge (“the extension”, formerly Cursor Usage Tracker & Badge) is an unofficial, open-source Chrome extension. It is not affiliated with, endorsed by, or sponsored by Grok, X, SpaceXSI, SpaceX, or Anysphere (Cursor).

## What the extension does

The extension shows your Grok Build (formerly Cursor) usage in the Chrome toolbar and popup. On The X Subscription: the weekly included pool (shared across Grok Build, Bugbot, Grok Bot and Grok), its split by product, additional-usage spend against your monthly limit, and reset timing. On legacy plans (sold as Cursor): monthly First-party models and Other Models pools, on-demand spend vs. limit, plan tier, and billing-cycle reset timing.

## Data the extension accesses

To fulfill that single purpose, the extension:

1. **Reads your cursor.com session cookie** (`WorkosCursorSessionToken` on `cursor.com`) so it can call the cursor.com dashboard usage APIs while you are signed in. The extension does not ask you to paste a token and does not modify or store the cookie value separately.
2. **Requests usage summary data from `cursor.com`** (the same unofficial dashboard APIs used by the cursor.com spending/usage pages).
3. **Requests usage data from `grok.com`** with one read-only request (`GET /dashboard/api/dashboard/v2/usage-status`, the unofficial dashboard endpoint behind grok.com/dashboard/usage, where The X Subscription reports Grok Build usage) using your existing signed-in grok.com session. The extension does not read, copy, or store grok.com cookies.
4. **Stores a local cache** of usage state in Chrome’s `chrome.storage` on your device so the badge and popup can update without re-fetching every click. The cache holds: usage percentages (including the split by product), plan tier, reset times, last error, last refresh time, and money amounts shown on your usage dashboard — additional-usage or on-demand spend, your spending limit, and the amount remaining. The extension does not read or store your prepaid credit balance, name, email address, username, account ID, payment card, or billing details.

## What we do not do

- We do not operate a backend server for this extension.
- We do not send your usage data, cookies, or browsing activity to the extension author or any third party.
- We do not include analytics, advertising, or tracking SDKs.
- We do not sell or transfer user data.
- We do not use remote code; all JavaScript ships inside the extension package.

Network requests go only to `https://cursor.com/*` and `https://grok.com/*` so the extension can read your usage while you are logged in. The privacy practices of Anysphere (cursor.com) and SpaceXSI (grok.com) apply to data they process on their servers.

## Limited Use

The extension’s use of information received from the `cursor.com` and `grok.com` dashboards complies with the [Chrome Web Store User Data Policy](https://developer.chrome.com/docs/webstore/program-policies/user-data-faq), including the Limited Use requirements:

- **Allowed use.** The data is used only to provide the extension’s single purpose: showing your Grok Build (formerly Cursor) usage in the Chrome toolbar and popup.
- **Allowed transfer.** The data is not transferred to anyone. It stays in Chrome’s local storage on your device.
- **No advertising.** The data is never used or transferred for personalized advertising, retargeting, or any other advertising purpose.
- **No human reading.** No person, including the extension’s author, can read your data. It never leaves your device.

## Permissions

| Permission | Why |
|---|---|
| `storage` | Cache usage state locally for the badge and popup |
| `cookies` | Detect a signed-in cursor.com session (`WorkosCursorSessionToken`) |
| `alarms` | Refresh usage on a timer (~every 3 minutes) |
| Host: `https://cursor.com/*` | Call the cursor.com dashboard usage APIs (legacy plans) |
| Host: `https://grok.com/*` | Call the Grok dashboard usage APIs (The X Subscription) |

## Contact

Questions or privacy requests: open an issue at  
https://github.com/zealot-network/cursor-usage-badge/issues

Source code:  
https://github.com/zealot-network/cursor-usage-badge
