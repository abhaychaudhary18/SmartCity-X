from pyspark.sql import SparkSession

spark = SparkSession.builder \
    .appName("SmartCityX-SQL-Wildcard") \
    .master("local[*]") \
    .getOrCreate()

path = "C:/Users/Lenovo/OneDrive/Desktop/SmartCityX/data/traffic.csv"

df = spark.read.csv(path, header=True, inferSchema=True)

result = df.filter(
    df.weather_description.like("%clouds%")
).select(
    "date_time",
    "weather_main",
    "weather_description",
    "traffic_volume"
)

result.show(10, truncate=False)

print("Matching Records:", result.count())

spark.stop()