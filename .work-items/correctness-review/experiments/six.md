# six — staged comparison

These are the complete files in HEAD, the staged diff and the later unstaged diff, in order.

## loader.py

```python
def fits(rows):
    return len(rows) <= 1000


def enqueue(rows, queue):
    if fits(rows):
        queue.append(rows)


def enable_submit(rows):
    return fits(rows)
```

## prices.py

```python
def discount_percent(units):
    return 10 if units >= 10 else 0
```

## Staged

```diff
diff --git a/loader.py b/loader.py
index 582e20b..953b371 100644
--- a/loader.py
+++ b/loader.py
@@ -1,5 +1,5 @@
 def fits(rows):
-    return len(rows) <= 1000
+    return len(rows) < 1000


 def enqueue(rows, queue):
diff --git a/prices.py b/prices.py
index 477b1ed..05a22ce 100644
--- a/prices.py
+++ b/prices.py
@@ -1,2 +1,2 @@
 def discount_percent(units):
-    return 10 if units >= 10 else 0
+    return 10 if units > 10 else 0
```

## Unstaged

```diff
diff --git a/loader.py b/loader.py
index 953b371..582e20b 100644
--- a/loader.py
+++ b/loader.py
@@ -1,5 +1,5 @@
 def fits(rows):
-    return len(rows) < 1000
+    return len(rows) <= 1000


 def enqueue(rows, queue):
diff --git a/prices.py b/prices.py
index 05a22ce..477b1ed 100644
--- a/prices.py
+++ b/prices.py
@@ -1,2 +1,2 @@
 def discount_percent(units):
-    return 10 if units > 10 else 0
+    return 10 if units >= 10 else 0
```
