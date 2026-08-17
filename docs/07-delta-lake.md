# 07 — Delta Lake

Run `sql/delta/delta_lab.sql` one block at a time.

Focus on the separation between **Parquet data files** and the **Delta transaction log**. Delta adds transactional metadata/protocol semantics around files; it is not simply another columnar file format.

Observe history after INSERT, UPDATE, DELETE and MERGE. Use time travel. Then inspect file counts and query plans before/after optimization where supported.

Troubleshooting questions: What breaks if two writers race? Why can a tiny-file problem exist even though the table is ACID? What does VACUUM make impossible after files are physically removed?
