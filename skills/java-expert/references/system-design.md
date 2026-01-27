# System Design: Performance & Stability

Use this guide for diagnosing issues and designing robust systems.

## 1. Troubleshooting Guide

### High CPU Usage
1.  **Top Threads**: `top -H -p <pid>` to find consuming threads.
2.  **Stack Trace**: `jstack <pid> | grep <thread-hex>` to see what code is running.
3.  **Common Causes**:
    - Infinite loops.
    - Frequent Full GC (check GC logs).
    - Serialization/Deserialization storms.

### Memory Leak / OOM
1.  **Dump**: Capture heap dump on OOM (`-XX:+HeapDumpOnOutOfMemoryError`).
2.  **Analyze**: Use MAT (Memory Analyzer Tool) or VisualVM.
3.  **Look for**:
    - Large `byte[]` (File IO buffering).
    - Objects accumulating in static Maps/Lists.
    - ThreadLocal variables not cleaned up.

### High Latency (Slowness)
1.  **Breakdown**: Is it App, DB, or Network? (Check Access Logs & Trace).
2.  **Database**: Check Slow Query Log. Missing index? Full table scan?
3.  **External Calls**: Are dependencies timing out?
4.  **Lock Contention**: Blocked threads waiting for locks.

## 2. Optimization Strategies

### Database
- **Indexing**: Index columns in WHERE, ORDER BY, GROUP BY. Avoid `SELECT *`.
- **Connection Pool**: Validate `HikariCP` settings (size = core_count * 2 + effective_spindle_count).
- **Batching**: Use `RewriteBatchedStatements=true` (MySQL) for bulk inserts.

### Caching Strategy
- **Read-Through**: Cache aside pattern.
- **Cache Penetration**: Use Bloom Filter or cache null values (short TTL).
- **Cache Avalanche**: Add jitter to expiration times.
- **Hot Key**: Local cache (Guava/Caffeine) + Remote cache (Redis).

## 3. Reliability & Capacity

- **Timeouts**: ALWAYS set connection and read timeouts. Never infinite.
- **Idempotency**: All write APIs must handle duplicate requests gracefully (Token or Unique Constraint).
- **Rate Limiting**: Protect system from surges (Token Bucket / Leaky Bucket).
- **Graceful Shutdown**: Handle SIGTERM to finish in-flight requests.
