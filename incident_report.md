# Sample Phishing Triage Report

> Training scenario only. All names, addresses, and indicators are fictional.

## Case summary
- **Case ID:** PHISH-TRAIN-001
- **Classification:** Suspected phishing
- **Artifact:** `sample_email.txt`
- **Status:** Analysed as a classroom exercise

## Observations
1. The subject uses urgency: "Password expires today".
2. The message threatens mailbox disablement to prompt action.
3. The Reply-To address uses a different domain from the From address.
4. A URL is present. It was recorded but not opened.
5. The sample uses reserved training domains and contains no real target.

## Assessment
These are suspicious social-engineering indicators. The sample should be
classified as **suspected phishing** for training purposes. This text-only
exercise does not establish the identity of a sender or prove malicious
infrastructure.

## Recommended defensive actions
- Verify the password-expiration notice through the organization's official IT channel.
- Do not reply, provide credentials, or open links from the message.
- If received in a real organization, report it to the security team.
- Follow approved procedures for message search, containment, and user notification.

## Evidence and limitations
- Evidence reviewed: From, Reply-To, Subject, message wording, and visible URL.
- Not performed: live URL access, attachment detonation, DNS lookups, or full-header authentication analysis.
- Conclusion is limited to the fictional training artifact.
