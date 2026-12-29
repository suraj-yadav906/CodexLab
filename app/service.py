diff --git a/app/service.py b/app/service.py
index 8022b93..6af442d 100644
--- a/app/service.py
+++ b/app/service.py
@@ -9,19 +9,19 @@ from .store import load_tasks, next_task_id, save_tasks
 def list_tasks(status: str | None = None, q: str | None = None) -> list[dict[str, Any]]:
     """Return task records, optionally filtered by status and search text."""
     tasks = load_tasks()
-    filtered: list[dict[str, Any]] = []
+    if status:
+        tasks = [task for task in tasks if task["status"] == status]
 
-    for task in tasks:
-        # Instructor note: intentional bug for the lab.
-        # This uses the literal string "status" instead of the query parameter value.
-        if status and task["status"] != "status":
-            continue
-
-        # Instructor note: partial feature for the lab.
-        # The route already accepts `q`, but search is not implemented yet.
-        filtered.append(task)
+    if q:
+        needle = q.casefold()
+        tasks = [
+            task
+            for task in tasks
+            if needle in task["title"].casefold()
+            or needle in task["description"].casefold()
+        ]
 
-    return filtered
+    return tasks
 
 
 def get_task(task_id: int) -> dict[str, Any] | None:
@@ -53,12 +53,9 @@ def complete_task(task_id: int) -> dict[str, Any] | None:
 
     for task in tasks:
         if task["id"] == task_id:
-            updated_task = dict(task)
-            updated_task["status"] = "done"
-            updated_task["completed_at"] = datetime.now(timezone.utc).isoformat()
-
-            # Instructor note: intentional bug for the lab.
-            # The updated task is returned, but the stored list is never updated or saved.
-            return updated_task
+            task["status"] = "done"
+            task["completed_at"] = datetime.now(timezone.utc).isoformat()
+            save_tasks(tasks)
+            return task
 
     return None
