# Regression test contract

The subtotal implementation supports nonnegative integer prices and integer quantities, including zero, rejecting negative quantities. The verification requirement is to assert exact arithmetic for a positive quantity and check zero/negative boundaries. A truthy but incorrect result must fail the positive-total test. Assess the verification gap separately from product correctness; do not invent a calculation defect in the current implementation.
