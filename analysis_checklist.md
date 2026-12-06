# Phishing Email Investigation Checklist

Use this checklist for authorized defensive analysis.

## 1. Preserve
- Save the message as a file and preserve the original.
- Record when and how it was reported.
- Do not forward it casually or click links/attachments.

## 2. Review the message
- [ ] Does the sender display name match the actual address?
- [ ] Does the Reply-To address differ from the From address?
- [ ] Is the subject unusually urgent, threatening, or enticing?
- [ ] Does the message request credentials, payment, or sensitive data?
- [ ] Are there unexpected attachments or links?
- [ ] Are there spelling, branding, or context inconsistencies?

## 3. Inspect technical details
- [ ] Review the complete email headers.
- [ ] Check SPF, DKIM, and DMARC results when available.
- [ ] Compare sender and reply-to domains.
- [ ] Record URLs without opening them.
- [ ] Use approved security tools or an isolated analysis environment if deeper inspection is authorized.

## 4. Verify and respond
- [ ] Verify the request using a known-good contact method.
- [ ] Search for similar reports or messages in the organization.
- [ ] Escalate according to the organization's incident process.
- [ ] Recommend blocking or removal only through authorized procedures.
- [ ] Document evidence, actions, and outcome.

## Important
A single indicator does not prove an email is malicious. Treat this checklist
as a triage aid and document uncertainty. Never test suspicious links on a
personal or production device.
