from pyspark.sql import SparkSession

spark = SparkSession.builder \
    .appName("SmartCityX-WhereFilter") \
    .master("local[*]") \
    .getOrCreate()

path = "C:/Users/Lenovo/OneDrive/Desktop/SmartCityX/data/traffic.csv"

df = spark.read.csv(path, header=True, inferSchema=True)

result = df.select(
    "date_time",
    "weather_main",
    "traffic_volume"
).where(
    df.traffic_volume > 6000
).orderBy(
    df.traffic_volume.desc()
)

print("Records with Traffic Volume > 6000:")

result.show(10, truncate=False)

print("Total Matching Records:", result.count())

spark.stop()