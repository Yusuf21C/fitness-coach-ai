# Fitness Coach AI

An adaptive fitness coaching prototype that explains how recent workout logs shape its weekly plan.

## Run the example and checks

Requires Node.js 20 or later. No dependencies or API key are needed.

```sh
node example.mjs
```

The example exits with a nonzero status if an assertion fails and otherwise prints sample JSON.

## Design

The planner uses goal, equipment, availability, and the four newest entries from a chronologically ordered workout log. High effort and missed sessions reduce the next plan. A discomfort entry pauses it. This version uses transparent planning rules and synthetic wellness examples.
