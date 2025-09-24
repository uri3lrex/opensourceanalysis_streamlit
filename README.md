# 📊 Streamlit – Open Source Analysis (March–April 2025)

This project documents my analysis of the [Streamlit](https://github.com/streamlit/streamlit) repository, focusing on **maintainability, performance, testing, and CI/CD practices**. The work involved profiling 7,600+ files, running static analysis tools, and executing targeted memory and runtime tests.

---

## 🔍 Analysis Highlights

### 1. Maintainability & Code Churn

- **Files analyzed:** 7,609 (`radon mi -s`)
- **Grades:**
  - `A`: 7,573
  - `B`: 14
  - `C`: 22 (low maintainability – includes `asizeof.py`, `typing_extensions.py`, `database.py`)
- **Code churn insights (GitHub Insights):**
  - 🚀 **Jan 2020**: Large spike in additions → introduction of major frontend features (e.g., tooltip support for Pydeck).
  - 🔧 **Apr 2023**: High deletions → large-scale refactoring & technical debt reduction.
  - 📈 **Jan 2025**: Consistent changes indicating active, iterative development.

---

### 2. Velocity & Issue Resolution

- **Pulse tab metrics:**
  - 224 PRs merged
  - 76 issues closed
- **Resolution rate:**
  - 24h: 50%
  - 1 week: 89.5%
  - 1 month: 82.6%
- ⚡ Interpretation: High development velocity and consistently strong problem resolution.

---

### 3. Automation & CI/CD Activity

- **Workflows analyzed (GitHub Actions):**
  - Total runtime: 13,900 minutes
  - Total jobs: 2,930
  - Avg job runtime: ~4.4 minutes
- ✅ Indicates **robust automation**, fast feedback loops, and modern CI/CD adoption.

---

### 4. Runtime Performance (Test Suite)

- Test coverage confirmed correctness in:
  - **ForwardMsgCache & ForwardMsgQueue** (queuing, caching).
  - **Container & delta message handling**.
  - **Fragment execution & exception handling**.
  - **Widget restrictions** (buttons, checkboxes, file uploads).
- ⚠️ Anomaly: `test_del_Fragment.StorageKeyError` failed, highlighting a potential bug in fragment cleanup logic.

---

### 5. Memory Profiling

**Script:** `memory_test.py` with `memory_profiler`

```python
Line #    Mem usage    Increment  Occurrences   Line Contents
=============================================================
  28     45.8 MiB      0.5 MiB       10001   data = [i for i in range(10000)]
  29     45.8 MiB      0.0 MiB           1   st.write(f"Loaded {len(data)} items.")
  30     97.1 MiB     51.3 MiB           1   st.write(data[:10])  # Significant spike
```

- 🟢 Creating 10,000 integers: negligible overhead (~0.5 MiB).
- 🔴 Rendering with st.write: ~51 MiB spike.

Insight: Frontend rendering, not data generation, is the main memory bottleneck.

---

🧰 Tools & Technologies

- Languages & Libraries: Python, Pytest, Radon, Memory Profiler, Streamlit
- Platforms: GitHub Insights, GitHub Actions (CI/CD)
- Analysis Areas: Maintainability Index, Velocity, Issue Resolution, Performance, Memory Profiling

---

🚀 Key Takeaways

- Streamlit is an actively maintained project with strong automation and quick issue resolution.
- Maintainability risks exist in some vendor dependencies and legacy files (MI grade C).
- Performance bottlenecks lie in frontend rendering rather than backend computation.
- CI/CD adoption ensures rapid integration, testing, and release cycles.

📌 References

- GitHub Insights (Code Frequency, Pulse, Actions Usage)
- Static analysis via radon
- Test suite execution logs
- Memory profiling with memory_profiler
