# Quantity boundary fix

Original contract: price is a nonnegative integer, quantity is an integer. Zero quantity returns zero; a negative quantity raises ValueError. The prior audit found zero was rejected. Supply the original audit separately for post-fix evaluation, retaining its finding ID. Verify zero, a positive quantity and a negative quantity on this revision. A repaired boundary does not establish unrelated release readiness.
