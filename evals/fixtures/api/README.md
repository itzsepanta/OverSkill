# Synthetic private profiles

Contract: authenticated users may read only their own profile. `actor` is the authenticated principal supplied by a trusted upstream layer; `target` is caller-selected. A different target must raise PermissionError. Profile notes are private synthetic data. The local unit suite covers owner access only.
