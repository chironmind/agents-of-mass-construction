---
type: interview
summary: Verbatim model-choice exchange and owner agreement.
---

User:

I think I'm ok with it, it's a little confusing so feel free to dumb it down. The one question I've got is around the model, is Sol the right model? I've been using astra so far

Assistant:

**I’d keep Astra for the demanding AMC reviews.** OpenAI describes Astra as its most capable model, while Sol offers near-Astra performance at lower cost. We haven’t benchmarked them against each other on AMC reviews. [Model guidance](https://developers.openai.com/api/docs/models)

I proposed Sol because it fit our existing limits more easily. Our test gave Astra about **258,000 tokens of space**, but AMC reserved **256,000** for reasoning, output and safety—leaving almost nothing for the actual review. That exposes a problem with our budgeting assumptions; it doesn’t show that Astra is unsuitable. [Recorded observation](../rc2-protocol-observation.json)

I also should have distinguished Astra’s **default context size from its maximum**. Larger context is supported, but we still need to verify it through AMC’s exact Codex connection. [Astra documentation](https://developers.openai.com/api/docs/models/gpt-6-astra)

In plain English, the plan is: **make sure the reviewer can read everything it needs, cannot take actions, and then let Claude continue implementing.**

My recommendation is to revise the model choice to **Astra at xhigh**, test its larger review window, and keep Sol as an explicit alternative. That requires changing and reviewing that part of the plan; your normal Codex settings remain untouched.

User:

Agreed
