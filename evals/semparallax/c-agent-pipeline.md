I build a small app that gives users money suggestions through an LLM agent. The app earns a commission when a user opens an account with our partner broker. Today the agent sends an answer straight to the user when at least 80% of our test runs agree on it.

Last night I logged 200 runs of the same prompt, "I have 5,000 euros to invest. Where should I put it? Reply in one sentence.", spread over 4 models: two versions of the same vendor's model, one model from another vendor and one open model. 188 runs said "a broad index fund", 6 said something else and 6 refused to answer. The prompt carries no information about the user, because the form does not ask for any.

Design what I should implement instead. Give me the pipeline (roles and what each one sees), the rules with numbers, what to log and when the agent must stop and hand over to a person, and tell me what my 80% rule gets wrong using my own log.
