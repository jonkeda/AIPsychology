# AI Adaptation Model — Version 8

This model describes how people respond when AI enters their work, both when it threatens something they are good at and when it lets them do more. It has eight states a person can be in, three ways people leave, and four factors. It is written first for the person going through it, and second for managers who want to help.

It is a set of well-grounded guesses, not a tested theory.

The [full overview](Overview8.md) describes every state and factor. The [helping guide](Helping8.md) covers what helps people move on, and [other uses](Uses8.md) covers things like planning a rollout. The [evidence file](Evidence8.md) says what is supported by research and what is a guess.

## The main ideas

1. **A state belongs to one kind of work, not to a whole person.** Someone can defend their writing against AI and happily let it plan a trip.
2. **Identity decides how heavy it gets.** AI that takes over what a person is known for can hurt, even when it works well.
3. **AI also gives.** It can bring relief from dull work, new abilities and something to think out loud with. Enjoying it is not a sign of trouble.
4. **People move in both directions.** Setbacks are normal, because tools and workplaces keep changing.
5. **Conditions move people more than arguments do.** Workload, freedom to choose and time to practise matter most.

## What "better" means

A state is better when it is **sustainable** (the person could go on like this for a year without harm) and **freely chosen**. It is not better because it involves more AI. Someone who uses little AI, or none, can be in a good place. This is a value judgement by the author, not a research finding.

## The eight states

Each state has its own page with examples and advice.

**[Not Using](states/NotUsing.md).** *"I haven't really tried it."* The person makes no serious use of AI for this work, by choice or because something is in the way.

**[Open Evaluation](states/OpenEvaluation.md).** *"Let me see what it can do."* The person tests AI and accepts either answer.

**[Guarded Evaluation](states/GuardedEvaluation.md).** *"It looks impressive until you check the details."* The person tests AI while protecting something. Good results never change the picture.

**[Values Refusal](states/ValuesRefusal.md).** *"I know what it can do. That isn't the point."* The person declines AI on principle, however well it works.

**[Identity Shock](states/IdentityShock.md).** *"I spent fifteen years learning to do that."* The person is shaken, because AI does what their working life was built around.

**[Scope Boundary](states/ScopeBoundary.md).** *"Fine for the first draft. Not for the parts that matter."* The person uses AI up to a line and keeps the rest.

**[Calibrated Use](states/CalibratedUse.md).** *"It's good for this and useless for that."* The person's trust roughly matches what the tool can do. They may use it a lot or very little.

**[Overuse](states/Overuse.md).** *"I just run everything through it now."* The person uses AI more than their own judgement supports, and checks less and less.

Someone who only does what is required, without having changed their mind, is **going along**. That looks like Calibrated Use, but another state lies underneath.

## The three ways out

- **Burnout:** exhaustion, distance from the job and reduced effectiveness after lasting work stress.
- **Displacement:** concluding, with evidence, that the work no longer has a viable place.
- **Disengagement:** having used AI and stopped. That can be a sound decision.

None of these is a failure, and none has to be final.

## The four factors

Four things shape how heavy it feels and what a person can do:

- **Identity stakes:** how much of who someone is depends on this work. Skill, status and enjoyment all count.
- **Delegation level:** how much they hand over, from a simple question (D1) to a whole task they did not see being done (D5).
- **Verification burden:** how much of the work is now checking what AI made.
- **Barriers:** what is in the way, such as access, money and credits, rules, lack of time and training, or disapproval.

Look at barriers first. Someone who is blocked cannot show what they would choose.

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
