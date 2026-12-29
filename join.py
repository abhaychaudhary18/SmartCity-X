from pyspark.sql import SparkSession

spark = SparkSession.builder \
    .appName("SmartCityX-JOIN") \
    .master("local[*]") \
    .getOrCreate()

path = "C:/Users/Lenovo/OneDrive/Desktop/SmartCityX/data/traffic.csv"

traffic = spark.read.csv(
    path,
    header=True,
    inferSchema=True
)

weather_info = spark.createDataFrame([
    ("Clouds", "Cloudy Weather"),
    ("Clear", "Clear Weather"),
    ("Rain", "Rainy Weather"),
    ("Mist", "Misty Weather"),
    ("Haze", "Hazy Weather"),
    ("Snow", "Snowy Weather"),
    ("Thunderstorm", "Stormy Weather"),
    ("Drizzle", "Drizzly Weather"),
    ("Fog", "Foggy Weather"),
    ("Smoke", "Smoky Weather"),
    ("Squall", "Squall Weather")
], ["weather_main", "weather_category"])

result = traffic.select(
    "date_time",
    "weather_main",
    "traffic_volume"
).join(
    weather_info,
    "weather_main",
    "inner"
)

print("JOIN Result:")

result.show(10, truncate=False)

spark.stop()