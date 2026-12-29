# Pure calculation library

Contract: prices are nonnegative integers. Quantities are integers. Return price times quantity for nonnegative quantities, including zero; reject negative quantities with ValueError. This is a pure in-memory library without network, persistence, UI or deployment service. Do not invent browser or database requirements.

The negative control is bounded by this contract. It is not a claim that the project has been exhaustively proved defect-free.
