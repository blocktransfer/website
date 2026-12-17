# Minor-to-adult account review: draft design

[Issue #10](https://github.com/blocktransfer/website/issues/10). Do not classify anyone, query account activity, collect personal information or enable a scheduler using this document.

Before automation, have the policy owner validate applicability and timing under the published [lost-securityholder rule](https://www.ecfr.gov/current/title-17/chapter-II/part-240/section-240.17Ad-17), relevant child privacy and custodial requirements, and the actual account relationship. Decide which authoritative record may establish guardian authority or an approved age transition, how conflicting evidence is resolved, and which actions may proceed in each confirmed state. A missing birthdate or activity signal is not proof of an account state.

Proposed workflow: queue a restricted human review for reliably flagged transitions and uncertain custody. Record only opaque case ID, policy version, relevant event time, decision, actor and review status in the authorized log. Define the event triggering any deadline with the policy owner; never infer it from a chain timestamp alone. Keep real PII and source evidence in the restricted identity system. Schedule only approved actions after audit, access, retention and human approval design is complete.

Test with synthetic circumstances: missing/ambiguous age, duplicate alert, affirmatively known transition with existing custody, reversed decision, interrupted retries and authorization denied. Confirm no age guessing, passive identity search, or new record disclosure. The current public policy and production scheduling remain untouched.
