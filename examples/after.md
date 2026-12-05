# Customer onboarding: send the first task, not the checklist

At Fernhill, we replaced the onboarding checklist with a single first task. Across 23 customers between March and August 2025, median time to first live workflow fell from 41 days to 19 days. Maya Okafor, Fernhill's head of support, put it this way: "We stopped sending the checklist and started sending the first task."

## 1. One first task instead of the checklist

Onboarding stalls on day one. Customers receive a 34-item checklist, and nobody owns the first task.

The time available to get past that is short. In a 2025 survey of 312 admins (https://fernhill.example/onboarding-report), 58% said the first week decided whether they kept using a tool. The checklist arrives at the start of exactly that week.

## 2. No kickoff call for accounts under 50 seats

The second stall is the kickoff call. Admins wait for a call that takes 9 days to schedule on average, which is longer than the week the survey respondents described.

Not every account needs the call, and seat count turned out to be the dividing line:

- For accounts with fewer than 50 seats, a recorded walkthrough is enough. Those that skipped the call went live 6 days sooner.
- Accounts with 50 seats or more went live 4 days later without a call, so we kept it for them.

## 3. Time to first live workflow as the metric

We track time to first live workflow with `fernhill report ttflw --cohort 2025-03`. The same report as CSV:

```sh
fernhill report ttflw --cohort 2025-03 --format csv
```

The drop from 41 days to 19 is a median across 23 customers. It tells you what happened on those accounts, not what will happen on yours. The check for your team is the same measurement on your own accounts: median time to first live workflow before the change and after it.

The report is part of Fernhill. To see it, [book a demo](https://fernhill.example/demo).
