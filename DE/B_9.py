from pyspark.sql import SparkSession
from pyspark.sql import functions as F

spark = SparkSession.builder.appName("SalesAnalysis").getOrCreate()
sales = spark.read.table("sales")

# Total quantity sold per city for UPI payments, highest quantity first.
upi_qty_by_city = (
    sales.filter(F.col("payment") == "UPI")
    .groupBy("city")
    .agg(F.sum("qty").alias("total_qty"))
    .orderBy(F.col("total_qty").desc())
)

print("UPI quantity sold per city:")
upi_qty_by_city.show(truncate=False)

# Replace missing payment values and label bulk sales.
sales_updated = (
    sales.withColumn(
        "payment",
        F.coalesce(F.col("payment"), F.lit("Unknown"))
    )
    .withColumn(
        "bulk",
        F.when(F.col("qty") >= 2, F.lit("Yes")).otherwise(F.lit("No"))
    )
)

bulk_yes_count = sales_updated.filter(F.col("bulk") == "Yes").count()
print("Rows with bulk = 'Yes':", bulk_yes_count)
