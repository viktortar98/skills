# How should a repository help a new agent understand a task?

An agent starting a task often lacks the project history that a returning developer
remembers. It may see a temporary workaround and assume it should follow that pattern
in new code. It may also miss a requirement that nobody would think to search for
without knowing how people use the product.

For each common task, consider everything the agent needs to understand, including
code it will never edit. The agent should be able to find that information in a few
predictable places. Most of what it reads in each place should be relevant to the task.

An agent that knows it needs to investigate a decision can often find the answer in
a transcript. That only works if it knows what to ask and can access the conversation.
Agents working for other developers may lack that access. When missing a fact would
be costly, consider how those agents will discover it during ordinary work. Saving
one file read alone is a poor reason to maintain a separate summary of the code.

## What remains open

[repo-shape](../skills/repo-shape/SKILL.md) groups code by what changes together.
[organizing-prose](../skills/organizing-prose/SKILL.md) asks what readers need to
understand together and how they find it. Should the guidance in `repo-shape` apply
that same question to code?

For example, several parts of a program might implement the same business rule.
An author might want to add a warning to the project instructions so that future
agents remember to update every copy. If all those parts can use one implementation,
the author can explain the reason for the rule there. The guidance in
[invariants](../skills/invariants/SKILL.md) can help determine how to enforce the
rule even if an agent misses the explanation.
