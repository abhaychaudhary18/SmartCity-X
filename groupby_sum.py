from pyspark.sql import SparkSession
from pyspark.sql.functions import sum

spark = SparkSession.builder \
    .appName("SmartCityX-GroupBySum") \
    .master("local[*]") \
    .getOrCreate()

path = "C:/Users/Lenovo/OneDrive/Desktop/SmartCityX/data/traffic.csv"

df = spark.read.csv(
    path,
    header=True,
    inferSchema=True
)

result = df.groupBy(
    "weather_main"
).agg(
    sum("traffic_volume").alias("total_traffic")
).orderBy(
    "total_traffic",
    ascending=False
)

print("Total Traffic Volume by Weather:")

result.show(truncate=False)

spark.stop()