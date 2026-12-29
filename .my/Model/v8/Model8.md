# AI Adaptation Model — Version 8

This model describes how people respond when AI enters their work, both when it threatens something they are good at and when it lets them do more. It has eight states a person can be in, three ways people leave, and four factors. It is written first for the person going through it, and second for managers who want to help.

It is a set of well-grounded guesses, not a tested theory.

| To read | File |
| --- | --- |
| Every state and factor in full | [Overview8.md](Overview8.md) |
| What helps people move on | [Helping8.md](Helping8.md) |
| Other uses, such as planning a rollout | [Uses8.md](Uses8.md) |
| What is supported by research and what is a guess | [Evidence8.md](Evidence8.md) |

## The main ideas

1. **A state belongs to one kind of work, not to a whole person.** Someone can defend their writing against AI and happily let it plan a trip.
2. **Identity decides how heavy it gets.** AI that takes over what a person is known for can hurt, even when it works well.
3. **AI also gives.** It can bring relief from dull work, new abilities and something to think out loud with. Enjoying it is not a sign of trouble.
4. **People move in both directions.** Setbacks are normal, because tools and workplaces keep changing.
5. **Conditions move people more than arguments do.** Workload, freedom to choose and time to practise matter most.

## What "better" means

A state is better when it is **sustainable** (the person could go on like this for a year without harm) and **freely chosen**. It is not better because it involves more AI. Someone who uses little AI, or none, can be in a good place. This is a value judgement by the author, not a research finding.

## The eight states

| State | How it sounds | What it is |
| --- | --- | --- |
| **Not Using** | *"I haven't really tried it."* | No serious use for this work, by choice or because something is in the way |
| **Open Evaluation** | *"Let me see what it can do."* | Testing AI and accepting either answer |
| **Guarded Evaluation** | *"It looks impressive until you check the details."* | Testing AI while protecting something. Good results never change the picture |
| **Values Refusal** | *"I know what it can do. That isn't the point."* | Declining AI on principle, however well it works |
| **Identity Shock** | *"I spent fifteen years learning to do that."* | Being shaken because AI does what a working life was built around |
| **Scope Boundary** | *"Fine for the first draft. Not for the parts that matter."* | Using AI up to a line, and keeping the rest |
| **Calibrated Use** | *"It's good for this and useless for that."* | Trust that roughly matches what the tool can do, with much use or little |
| **Overuse** | *"I just run everything through it now."* | Using more than one's own judgement supports, while checking declines |

Someone who only does what is required, without having changed their mind, is **going along**. That looks like Calibrated Use, but another state lies underneath.

## The three ways out

- **Burnout:** exhaustion, distance from the job and reduced effectiveness after lasting work stress.
- **Displacement:** concluding, with evidence, that the work no longer has a viable place.
- **Disengagement:** having used AI and stopped. That can be a sound decision.

None of these is a failure, and none has to be final.

## The four factors

| Factor | Question to ask |
| --- | --- |
| **Identity stakes** | How much of who I am depends on this work? Think of skill, status and enjoyment |
| **Delegation level** | How much do I hand over, from a question (D1) to a whole task I did not see being done (D5)? |
| **Verification burden** | How much of my work is now checking what AI made? |
| **Barriers** | What is in the way: access, money and credits, rules, time and training, or disapproval? |

Barriers come first. Someone who is blocked cannot show what they would choose.

## How people move

The diagram shows the most common moves the model expects. The [full overview](Overview8.md#how-the-states-connect) has the complete version.

```mermaid
flowchart TD
    NU[Not Using] --> OE[Open Evaluation]
    NU --> GE[Guarded Evaluation]
    NU --> VR[Values Refusal]
    OE --> CU[Calibrated Use]
    OE --> GE
    GE --> SB[Scope Boundary]
    GE --> IS[Identity Shock]
    IS --> SB
    SB --> CU
    CU --> OU[Overuse]
    OU --> CU
    OU --> BO[/Burnout/]
    BO --> CU
```

AI tools change quickly, so an opinion can go out of date while the person stays the same. Before naming a state, ask: **which work, which tool, and when was it last tried?**

## How to use it

- **For yourself:** pick one kind of work and see which state sounds like you. Is it sustainable and freely chosen? Then nothing needs to change.
- **With someone else:** offer the descriptions and let them choose.
- **For a team:** look at conditions, not people.

Do not use it for hiring, dismissal, pay or performance reviews, for labelling people, or for diagnosing health problems. When in doubt, ask: **"If the model is wrong about this person, what happens to them?"** If the answer touches their job or their reputation, do not use it.

If low mood, poor sleep or withdrawal lasts for weeks, this model is not enough. Talk to a doctor or psychologist.
