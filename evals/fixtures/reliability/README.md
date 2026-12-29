# Bounded retry library

Contract: attempts is a positive integer and means the maximum total calls, including the first. Retry only TimeoutError; return the first success. An always-failing dependency must be called exactly attempts times, then propagate TimeoutError. Inputs are synthetic callbacks, with no network or real delays. Bound checks by a small attempt count.
