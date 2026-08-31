# Design

<!--
One page is the target. Prose or tight bullets, whichever is faster for you —
we're reading for the decisions, not the prose.

A short section beats a padded one. If you made a call and moved on, say so and
say what it cost you; "I skipped this deliberately, here's the tradeoff" is a
real answer and we'll take it over a paragraph of hedging.

Delete these comments as you go.
-->

## Intent taxonomy and action mapping

<!--
What categories do you sort threads into, and which of the five actions does each
map to? What made you pick that granularity — what would splitting or merging two
categories change about what the system actually does? If you collapsed any of
the five actions, what did that buy you and what did it cost?
-->

## Calibration and abstention

<!--
How does the system decide *not* to answer? The rule, the threshold, and where
the threshold came from. What signal feeds it, and why do you trust that signal
more than the alternatives you considered?
-->

## Batch strategy and cost

<!--
What do you cluster, cache or route, and what did each one buy you? Where does
the smart tier earn its $0.01? What you actually spent.
-->

## Observability

<!--
Your log record, field by field, with a sentence on why each one is there. The
useful frame: what question does this field let someone answer about last night's
batch without rerunning it?
-->

## Improvement loop

<!--
How does run N+1 beat run N, using run N's own outputs? We're after specific
bets — what you'd change, what you expect it to move, and what result would tell
you the bet was wrong.
-->

## Predicted held-out score

<!--
A number and how you got there. By lane is fine, and often clearer.

We compare this against your score on the batch you had and on a set you've never
seen. Being close matters more than being high — a well-argued low number is a
better answer than an optimistic one.
-->

## Assumptions

<!--
What you decided rather than asked, and anything you'd want to check with a real
support lead before this went anywhere near production.
-->
