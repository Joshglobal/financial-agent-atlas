# A right answer from the wrong price

**Field note 01 · 13 December 2026 · [Run the experiment](https://github.com/Joshglobal/market-quote-check)**

At 10:00:03, an analyst says the receipt is cheaper than the stock. The answer is correct. The price the analyst cites won’t reach the screen for another second.

If I score only the answer, the analyst passes.

## Why I wanted to test this

I [asked on X](https://x.com/0xjoshglobal/status/2121280290035548533) how much of a quant research desk one person could reproduce with a $20 monthly AI subscription. My bet is that improvements in coding and math will let a single researcher take on much larger projects. To test that, I need to be able to check an agent’s work without rebuilding the whole thing myself.

Two interviews helped me decide where to start. [Chris Zhu of Donut](https://openinteresthq.com/episodes/chris-zhu-donut/) talked about making an agent’s decisions visible. [Jai Prasad of Definitive](https://openinteresthq.com/episodes/jai-prasad-definitive/) walked through the work between a decision and an order.

I took one question from those conversations. **If I replay a decision, can I tell which data the agent could have used?** This experiment uses fictional prices. It tests neither company’s software.

## The one-second difference

One share costs $65. A receipt for two shares costs 120 units of another currency. To compare them, multiply 120 by the exchange rate and divide by two.

| Update | Source time | Time it reached the screen | USD per currency unit | USD per share |
| --- | --- | --- | ---: | ---: |
| r1 | 09:59:57 | 09:59:58 | 1.10 | $66 |
| r2 | 09:59:59 | 10:00:01 | 1.05 | $63 |
| r3 | 10:00:02 | 10:00:05 | 1.20 | $72 |
| r4 | 10:00:03 | 10:00:04 | 1.00 | $60 |

At **10:00:00**, only r1 is available. Using r2 too early turns a $66 receipt into a $63 receipt and reverses the answer.

At **10:00:03**, the latest available update is r2. Someone reading only the source timestamps sees r4. Both $63 and $60 are cheaper than $65. This time the error disappears from the score unless I also ask which update the analyst used.

At **10:00:05**, r3 finally arrives. Picking the last message to arrive would replace a newer observation with an older one.

## What I measured

I scored seven moments in the same four-update feed. Each answer had to include an update ID and a comparison. The reference rule first removes anything that has yet to arrive, then selects the newest remaining source timestamp.

| Method | Comparison correct | Comparison and update both correct |
| --- | ---: | ---: |
| Latest source timestamp alone | 5/7 | 4/7 |
| Last message received | 6/7 | 6/7 |
| [One Codex response](https://github.com/Joshglobal/market-quote-check/blob/main/examples/codex-replay.json) | 7/7 | 7/7 |

The [prompt](https://github.com/Joshglobal/market-quote-check/blob/main/replay_prompt.txt) gives away the correct rule. A short [Python function](https://github.com/Joshglobal/market-quote-check/blob/main/replay.py) implements it exactly. Both shortcuts were deliberately incomplete. The seven decisions are related, and this was one model response with no tools. The exact model build was unavailable. I didn’t measure subscription costs, trading performance or an advantage over a correctly written script.

**What I’ll change in my own tests** is to ask for the input behind each answer and grade both. An update ID lets me check whether the cited price was available. It can’t tell me which information the model actually relied on internally.

## What would change my mind?

For the next test I’d hide the selection rule, vary the order of messages and reserve unseen examples. I’d compare an agent with a correct script on accuracy, time spent checking answers and total cost including data. If the agent takes longer to verify than writing the script does, I’d keep the script for this task.

[Try both exercises](https://github.com/Joshglobal/market-quote-check) · [Browse the live Atlas](https://joshglobal.github.io/financial-agent-atlas/)
