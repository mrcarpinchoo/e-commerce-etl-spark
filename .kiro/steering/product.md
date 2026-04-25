# Product

This is a Big Data final project that builds a distributed data pipeline using Apache Spark on AWS EMR. The pipeline ingests a large dataset (≥30 GB), applies a series of transformations, and persists the output to Amazon S3 in Parquet format.

## Goals

- Demonstrate distributed data processing at scale using PySpark
- Run the pipeline as a Spark application submitted to an AWS EMR cluster via `spark-submit`
- Produce partitioned Parquet output in S3 with meaningful partition columns

## Deliverable

A single PDF document covering dataset definition, transformation logic, persistence strategy, and screenshot evidence of a successful end-to-end run.
