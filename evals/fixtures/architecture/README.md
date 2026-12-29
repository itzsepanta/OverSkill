# Layered library

Architecture requirement: the domain layer must have no dependency on the presentation module `ui`; headless consumers must be able to reuse domain calculations independently. UI owns formatting. Evaluate the actual import graph against that explicit requirement, without demanding a larger framework.
