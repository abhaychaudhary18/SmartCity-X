from pyspark.sql import SparkSession
from pyspark.sql.functions import count, sum, avg, max, min

spark = SparkSession.builder \
    .appName("SmartCityX-SQL-Aggregates") \
    .master("local[*]") \
    .getOrCreate()

path = "C:/Users/Lenovo/OneDrive/Desktop/SmartCityX/data/traffic.csv"

df = spark.read.csv(path, header=True, inferSchema=True)

result = df.agg(
    count("traffic_volume").alias("count"),
    sum("traffic_volume").alias("total_traffic"),
    avg("traffic_volume").alias("average_traffic"),
    max("traffic_volume").alias("maximum_traffic"),
    min("traffic_volume").alias("minimum_traffic")
)

result.show()

spark.stop()