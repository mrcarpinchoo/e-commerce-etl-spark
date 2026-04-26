# Tech Stack

## Languages & Frameworks

- **Python** — primary language for all pipeline code
- **Apache Spark (PySpark)** — distributed data processing engine
- **AWS EMR** — managed Spark cluster for job submission
- **Amazon S3** — data storage (input and output)
- **Docker / Docker Compose** — local Spark cluster for development and testing

## Libraries

- `pyspark` — Spark DataFrame API, SQL, UDFs
- `faker` — synthetic data generation
- `findspark` — locates Spark installation for local Jupyter notebooks
- `numpy` — numerical utilities

## Dataset Generation

Generate the local dataset using [mrcarpinchoo/e-commerce-dataset-generator](https://github.com/mrcarpinchoo/e-commerce-dataset-generator):

```bash
python3 -m venv .venv
source .venv/bin/activate
python dataset_generator.py
```

## Local Spark Cluster (Docker)

The local cluster is defined in `docker-compose.yml` at the project root. It consists of three services: `spark-master`, `spark-worker`, and `spark-notebook`.

### Start the cluster

```bash
docker build -t spark-base:1.0 ./docker/spark-base
docker compose up --build --scale spark-worker=1 -d
```

### Stop the cluster (preserve state)

```bash
docker compose stop
```

### Restart after stop

```bash
docker compose start
```

### Tear down completely

```bash
docker compose down
```

### Spark Master UI

Available at [http://localhost:9090](http://localhost:9090) once the cluster is running.

### Jupyter Notebook

Available at [http://localhost:8888](http://localhost:8888).

## SparkUtils

`src/SparkUtils.py` — production utility class:

- `__init__(app_name, master_url=None, jars=None, packages=None)` — builds a `SparkSession`. Omit all optional args on EMR.
- `generate_schema(fields)` — static method, builds a `StructType` from a list of `(field_name, type_string)` tuples.
- `count_nulls(df)` — static method, returns a DataFrame with null counts per column.

`src/SparkUtils_dev.py` — extends `SparkUtils` with `findspark.init()` for local Docker development. Use this in the notebook instead of `SparkUtils`.

## Production Deployment

Upload `main.py` and `src/SparkUtils.py` to S3, then submit via AWS CLI:

```bash
aws emr add-steps \
  --cluster-id <cluster-id> \
  --steps Type=Spark,Name="E-Commerce ETL Pipeline",ActionOnFailure=CONTINUE,Args=[--deploy-mode,cluster,--py-files,s3://<bucket>/src/SparkUtils.py,s3://<bucket>/src/main.py]
```

EMR instance profile must have S3 read/write permissions (`AmazonElasticMapReduceforEC2Role` covers this).

## Output Format

```python
df.write.mode("overwrite").partitionBy("<column>").parquet("s3://<bucket>/output/")
```
