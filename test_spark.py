from pyspark.sql import SparkSession

spark = SparkSession.builder \
    .appName("TestApp") \
    .master("local[*]") \
    .getOrCreate()

print("✅ Spark is running! Version:", spark.version)

spark.stop()
