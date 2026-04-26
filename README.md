# e-commerce-etl-spark

Batch processing pipeline built with Apache Spark on AWS EMR. Ingests a synthetic e-commerce dataset from S3, applies transformations, and persists aggregated results back to S3 in Parquet format.

## Run on Amazon EMR

Upload `main.py` and `src/SparkUtils.py` to S3, then submit the job:

```sh
aws emr add-steps \
  --cluster-id <cluster-id> \
  --steps Type=Spark,Name="E-Commerce ETL Pipeline",ActionOnFailure=CONTINUE,Args=[--deploy-mode,cluster,--py-files,s3://<bucket>/src/SparkUtils.py,s3://<bucket>/src/main.py]
```

`spark-submit` equivalent:

```sh
spark-submit \
  --deploy-mode cluster \
  --py-files \
    s3://<bucket>/src/SparkUtils.py \
    s3://<bucket>/src/main.py
```

## Local Development

Local Spark standalone cluster for development and testing, containerized using Docker and orchestrated with Docker Compose.

### Dataset

Generate the local dataset using [mrcarpinchoo/e-commerce-dataset-generator](https://github.com/mrcarpinchoo/e-commerce-dataset-generator).

### Prerequisites

- Docker
- Docker Compose

### Images

| Image              | Description                                                                                            |
| ------------------ | ------------------------------------------------------------------------------------------------------ |
| `spark-base:1.0`   | Base image built on Spark 4.0.1, Scala 2.13, Java 17 (Ubuntu). Includes Python 3 and Jupyter Notebook. |
| `spark-master:1.0` | Extends `spark-base`. Runs the Spark master process.                                                   |
| `spark-worker:1.0` | Extends `spark-base`. Runs a Spark worker process connected to the master.                             |

### Build and Start the Cluster

`spark-master` and `spark-worker` depend on `spark-base:1.0` being available locally, so it must be built first:

```sh
docker build -t spark-base:1.0 ./docker/spark-base

docker compose up --build --scale spark-worker=1 -d
```

Once running, the Spark Master UI is available at [http://localhost:9090](http://localhost:9090).

### Stop the Cluster

To stop the containers while preserving their state (fast restart):

```sh
docker compose stop
```

To start them again after a stop:

```sh
docker compose start
```

To stop and remove the containers entirely:

```sh
docker compose down
```

### Volume Mounts

| Host Path     | Container Path                  | Purpose                                            |
| ------------- | ------------------------------- | -------------------------------------------------- |
| `./notebooks` | `/opt/spark/work-dir/notebooks` | Jupyter notebooks shared across all cluster nodes. |
| `./data`      | `/opt/spark/work-dir/data`      | Input/output data accessible by all nodes.         |
| `./src`       | `/opt/spark/work-dir/src`       | Application source code shared across all nodes.   |
