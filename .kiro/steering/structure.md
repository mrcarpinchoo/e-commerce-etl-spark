# Project Structure

```
/
├── docker/
│   ├── spark-base/
│   │   └── Dockerfile            # Base image (Spark 4.0.1, Java 17, Python 3, Jupyter)
│   ├── spark-master/
│   │   ├── Dockerfile            # Extends spark-base, runs Spark master process
│   │   └── entrypoint.sh         # Master startup script
│   ├── spark-worker/
│   │   ├── Dockerfile            # Extends spark-base, runs Spark worker process
│   │   └── entrypoint.sh         # Worker startup script
│   └── README.md                 # Docker setup instructions
├── docs/
│   └── project-spec.md           # Assignment requirements and scoring rubric
├── src/
│   └── SparkUtils.py             # Reusable Spark utilities (session, schema, null checks)
├── notebooks/                    # Jupyter notebooks (exploration only)
├── data/                         # Local data for development/testing
├── docker-compose.yml            # Local Spark cluster definition
└── notebook.ipynb                # Main Jupyter notebook
```

## Conventions

- `src/SparkUtils.py` is the only shared utility module; additional utilities go here or in new modules under `src/`
- The notebook is for exploration only — production pipeline code belongs in `.py` files under `src/`
- All S3 paths, cluster IDs, and bucket names must be parameterized (not hardcoded)
- Transformations must remain lazy (no `.write` or `.show` calls) until the persistence step
- Docker images are tagged as `1.0` — update the tag in `docker-compose.yml` and the Dockerfiles together when making breaking changes
- `spark-master` and `spark-worker` both extend `spark-base:1.0`
