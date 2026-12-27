# Approval desk knowledge base

Start with the question you need to answer. Follow the source link before changing behavior.

| Question | Answer and evidence |
| --- | --- |
| What does a version match establish? | Only that the reported version matches the request. [Week 4 contract](../Development/Week-04/Paul/README.md) defines the simulated check. A mismatch hides scores and skips performance evaluation. |
| Does Flask use live scores? | Changing a synthetic input increased both the scorer and Flask missed count from zero to one in the [Week 6 probe](../Development/Week-06/Paul/check_live_input.py). This checks one path. |
| What remains to prove? | Check version failure independently, then test approval at and above the limit and review when baseline evidence is missing. See [acceptance checks](../Development/Capabilities.md). |

## Maintaining this page

Adapted from [Karpathy's LLM Wiki](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f). Keep original evidence in the weekly folders. Add a short sourced answer when a decision changes or a recurring question is resolved. Flag conflicting evidence for both owners. Check links and stale claims at weekly handoff and append the result to the [log](Log.md).

[Week 7 decision matrix](../Development/Week-07/README.md) explains why meeting the limit can still require Review. The baseline determines whether performance declined.

[Week 8](../Development/Week-08/README.md) adds local history. [Weeks 17–20](../Development/CryptoLab.md) separate receipt authentication, encrypted scoring and proof verification.

[About story](../../templates/about.html) follows one vendor update from a matching name to a blocked recommendation.
