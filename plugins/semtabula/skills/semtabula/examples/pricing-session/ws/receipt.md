# Thinking receipt

question: Should we move everyone to annual pricing?
v0_author: human
before: Yes. Annual plans lock customers in and half of them leave within a year anyway.
before_confidence: 80
after: Probably, for cash timing only. About 4 in 10 leave in a year, and a 20% discount costs about what churn already costs, so annual plans add little revenue.
after_confidence: 55
changed_my_mind: yes
surprises:
- my own churn figure gives 39.5% a year, not "half"
- the 20% discount (278.40 dollars) is almost equal to the expected first-year revenue of a monthly customer (279.32 dollars)
gaps_found:
- what the discount costs against churn | closed-by: calc
- the Acme case as evidence of satisfaction | closed-by: dropped
- whether support tickets cause people to leave | open
- whether annual plans put off new customers | open
plain_statement: At 4.1% monthly churn about 39.5% of customers leave within a year, and a 20% discount costs about what that churn already costs. Annual plans help cash timing; whether they help sign-ups or retention is untested.
unchecked:
- the 4.1% churn figure (taken from the dashboard)
- cancellations of annual plans (no log)
- hire cost for March
- ticket counts for churned and retained customers
