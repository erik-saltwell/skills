# five — staged comparison

These are the complete files in HEAD, the staged diff and the later unstaged diff, in order.

## groups.py

```python
def key(c):
    return c.id


def envelopes(batch):
    return {key(c) for c in batch}
```

## report.py

```python
from groups import key


def monthly_count(batch):
    return len({key(c) for c in batch})
```

## statement.py

```python
from groups import key


def statement(batch):
    return list({key(c): c for c in batch}.values())
```

## Staged

```diff
diff --git a/groups.py b/groups.py
index 603fb7a..37cd8b6 100644
--- a/groups.py
+++ b/groups.py
@@ -1,5 +1,5 @@
 def key(c):
-    return c.id
+    return c.email


 def envelopes(batch):
```

## Unstaged

```diff
diff --git a/report.py b/report.py
index 1d7fa0f..a5d9c69 100644
--- a/report.py
+++ b/report.py
@@ -2,4 +2,4 @@ from groups import key


 def monthly_count(batch):
-    return len({key(c) for c in batch})
+    return len({c.id for c in batch})
diff --git a/statement.py b/statement.py
index e009f98..ffacbf8 100644
--- a/statement.py
+++ b/statement.py
@@ -2,4 +2,4 @@ from groups import key


 def statement(batch):
-    return list({key(c): c for c in batch}.values())
+    return list({c.id: c for c in batch}.values())
```
