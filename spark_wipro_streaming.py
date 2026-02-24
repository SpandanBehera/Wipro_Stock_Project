from pyspark.sql import SparkSession
from pyspark.sql.types import StructType, StructField, StringType, DoubleType

spark = SparkSession.builder \
    .appName("WiproStreaming") \
    .getOrCreate()

schema = StructType([
    StructField("Date", StringType(), True),
    StructField("Open", DoubleType(), True),
    StructField("High", DoubleType(), True),
    StructField("Low", DoubleType(), True),
    StructField("Close", DoubleType(), True),
    StructField("Volume", DoubleType(), True),
    StructField("Company", StringType(), True),
    StructField("Daily_Return", DoubleType(), True)
])

df = spark.readStream \
    .schema(schema) \
    .option("header", True) \
   .csv("file:///C:/Users/swati/Downloads/streaming_data")

query = df.writeStream \
    .outputMode("append") \
    .format("console") \
    .start()

query.awaitTermination()