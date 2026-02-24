from pyspark.sql import SparkSession
from pyspark.sql.functions import avg, col

spark = SparkSession.builder \
    .appName("WiproBatchFinalSafe") \
    .getOrCreate()

# Read everything as STRING first
df = spark.read \
    .option("header", True) \
    .csv("wipro_cleaned_stock_data.csv")

# Safely cast numeric columns
df = df.withColumn("Open", col("Open").cast("double")) \
       .withColumn("High", col("High").cast("double")) \
       .withColumn("Low", col("Low").cast("double")) \
       .withColumn("Close", col("Close").cast("double")) \
       .withColumn("Volume", col("Volume").cast("double")) \
       .withColumn("Daily_Return", col("Daily_Return").cast("double"))

print("=== FIRST 5 ROWS ===")
df.show(5)

print("=== AVERAGE CLOSE PRICE ===")
df.groupBy("Company") \
  .agg(avg("Close").alias("Avg_Close_Price")) \
  .show()

spark.stop()