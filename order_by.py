from pyspark.sql import SparkSession

spark = SparkSession.builder \
    .appName("SmartCityX-OrderBy") \
    .master("local[*]") \
    .getOrCreate()

path = "C:/Users/Lenovo/OneDrive/Desktop/SmartCityX/data/traffic.csv"

df = spark.read.csv(path, header=True, inferSchema=True)

result = df.select(
    "date_time",
    "weather_main",
    "weather_description",
    "traffic_volume"
).orderBy(
    df.traffic_volume.desc()
)

print("Top 10 Highest Traffic Records:")

result.show(10, truncate=False)

spark.stop()