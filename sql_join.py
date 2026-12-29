from pyspark.sql import SparkSession

spark = SparkSession.builder \
    .appName("SmartCityX-SQL-JOIN") \
    .master("local[*]") \
    .getOrCreate()

path = "C:/Users/Lenovo/OneDrive/Desktop/SmartCityX/data/traffic.csv"

traffic_df = spark.read.csv(path, header=True, inferSchema=True)

weather_data = [
    ("Clouds", "Cloudy"),
    ("Clear", "Clear"),
    ("Rain", "Rainy"),
    ("Mist", "Misty"),
    ("Snow", "Snowy"),
    ("Drizzle", "Light Rain"),
    ("Haze", "Hazy"),
    ("Thunderstorm", "Storm"),
    ("Fog", "Foggy"),
    ("Smoke", "Smoky"),
    ("Squall", "Windy")
]

weather_df = spark.createDataFrame(
    weather_data,
    ["weather_main", "weather_category"]
)

result = traffic_df.select(
    "date_time",
    "weather_main",
    "traffic_volume"
).join(
    weather_df,
    "weather_main",
    "inner"
)

result.show(10, truncate=False)

spark.stop()