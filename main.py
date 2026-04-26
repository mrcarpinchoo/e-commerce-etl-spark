# project modules
from SparkUtils import SparkUtils

# libraries
from pyspark.sql.functions import col, sum, round, year

APP_NAME = "Final Project Part I: Batch Processing Pipeline with Apache Spark on AWS EMR"
BASE_PATH = "s3://pdm-project-e-commerce-dataset/data"

def main():
    spark = SparkUtils(APP_NAME).spark

    # --- schemas ---
    customers_schema = SparkUtils.generate_schema([
        ("customer_id", "int"),
        ("name", "string"),
        ("email", "string"),
        ("gender", "string"),
        ("signup_date", "date"),
        ("country", "string")
    ])

    products_schema = SparkUtils.generate_schema([
        ("product_id", "int"),
        ("product_name", "string"),
        ("category", "string"),
        ("price", "double"),
        ("stock_quantity", "int"),
        ("brand", "string")
    ])

    orders_schema = SparkUtils.generate_schema([
        ("order_id", "int"),
        ("customer_id", "int"),
        ("order_date", "date"),
        ("total_amount", "double"),
        ("payment_method", "string"),
        ("shipping_country", "string")
    ])

    order_items_schema = SparkUtils.generate_schema([
        ("order_item_id", "int"),
        ("order_id", "int"),
        ("product_id", "int"),
        ("quantity", "int"),
        ("unit_price", "double")
    ])

    # --- ingestion ---
    customers_df = spark.read \
        .option("header", "true") \
        .schema(customers_schema) \
        .csv(f"{BASE_PATH}/customers")

    products_df = spark.read \
        .option("header", "true") \
        .schema(products_schema) \
        .csv(f"{BASE_PATH}/products")

    orders_df = spark.read \
        .option("header", "true") \
        .schema(orders_schema) \
        .csv(f"{BASE_PATH}/orders")

    order_items_df = spark.read \
        .option("header", "true") \
        .schema(order_items_schema) \
        .csv(f"{BASE_PATH}/order_items")

    # --- column derivation ---
    orders_df = orders_df.withColumn("year", year("order_date"))

    # --- joins ---
    enriched_orders_df = order_items_df \
        .join(orders_df, on="order_id", how="inner") \
        .join(customers_df, on="customer_id", how="inner") \
        .join(products_df, on="product_id", how="inner")

    # --- filtering ---
    enriched_orders_df = enriched_orders_df \
        .filter(col("shipping_country") == "Mexico")

    # --- aggregations ---
    units_sold_by_category_df = enriched_orders_df \
        .groupBy("category") \
        .agg(sum("quantity").alias("total_units_sold")) \
        .orderBy("total_units_sold", ascending=False)

    revenue_by_year_df = enriched_orders_df \
        .withColumn("item_revenue", col("unit_price") * col("quantity")) \
        .groupBy("year") \
        .agg(round(sum("item_revenue"), 2).alias("total_revenue")) \
        .orderBy("year")

    revenue_by_payment_method_df = enriched_orders_df \
        .withColumn("item_revenue", col("unit_price") * col("quantity")) \
        .groupBy("payment_method") \
        .agg(round(sum("item_revenue"), 2).alias("total_revenue")) \
        .orderBy("total_revenue", ascending=False)

    # --- persistence ---
    enriched_orders_df.write \
        .mode("overwrite") \
        .partitionBy("shipping_country") \
        .parquet("s3://pdm-project-e-commerce-dataset/output/enriched_orders")

    units_sold_by_category_df.write \
        .mode("overwrite") \
        .partitionBy("category") \
        .parquet("s3://pdm-project-e-commerce-dataset/output/units_sold_by_category")

    revenue_by_year_df.write \
        .mode("overwrite") \
        .partitionBy("year") \
        .parquet("s3://pdm-project-e-commerce-dataset/output/revenue_by_year")

    revenue_by_payment_method_df.write \
        .mode("overwrite") \
        .partitionBy("payment_method") \
        .parquet("s3://pdm-project-e-commerce-dataset/output/revenue_by_payment_method")

    spark.stop()
# end def

if __name__ == "__main__":
    main()
# end if