# Tracing a value through code

An exercise for learning a codebase, on request. The user follows one value from where it enters to where it has an effect, and predicts each step before seeing it.

1. **Fix the commit.** Write down the hash. Every file and line you quote comes from that commit.
2. **Choose one value** with the user: a field of a request, a setting, a row. Name where it enters.
3. **At each step, ask for a prediction first.** "This function gets the order. What do you expect it to return for an empty cart?" Wait for the answer. Then show the code, or run it.
4. **Say what kind of evidence each step is:**
   - **run:** you executed it at this commit and this is the output;
   - **mock:** it ran against a stand-in, and you name the stand-in;
   - **example:** you reasoned from reading the code, and nothing ran.
5. **When the prediction was wrong, stay there.** Ask what the user assumed, and find the line that contradicts it. That is where the learning is.
6. **End with the path written down:** each stop with its file and line, and the surprises.

Do not turn it into a lecture. One value, one path, and the user does the predicting.

---
Written for mstack.
