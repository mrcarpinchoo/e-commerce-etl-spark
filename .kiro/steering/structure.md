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
├── docs/
│   └── project-spec.md           # Assignment requirements and scoring rubric
├── src/
│   ├── SparkUtils.py             # Reusable Spark utilities (session, schema, null checks)
│   └── SparkUtils_dev.py         # Extends SparkUtils with findspark for local development
├── notebooks/
│   └── etl-pipeline.ipynb        # ETL pipeline notebook for local development and testing
├── data/                         # Local dataset (gitignored)
├── docker-compose.yml            # Local Spark cluster definition
├── main.py                       # Production Spark application (spark-submit entry point)
├── LICENSE
└── README.md
```

## Conventions

- `main.py` is the production entry point submitted to EMR via `spark-submit`
- Use `SparkUtils` in production (`main.py`); use `SparkUtils_dev` in the notebook for local development
- The notebook is for exploration and testing only — production logic belongs in `main.py`
- All S3 paths, cluster IDs, and bucket names must be parameterized (not hardcoded)
- Transformations must remain lazy (no `.write` or `.show` calls) until the persistence step
- Docker images are tagged as `1.0` — update the tag in `docker-compose.yml` and the Dockerfiles together when making breaking changes
- `spark-master` and `spark-worker` both extend `spark-base:1.0`
- `data/` is gitignored — generate locally using [mrcarpinchoo/e-commerce-dataset-generator](https://github.com/mrcarpinchoo/e-commerce-dataset-generator)
