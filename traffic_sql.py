# from pyspark.sql import SparkSession

# spark = SparkSession.builder \
#     .appName("SmartCityX-SparkSQL") \
#     .master("local[*]") \
#     .getOrCreate()

# path = "C:/Users/Lenovo/OneDrive/Desktop/SmartCityX/data/traffic.csv"

# df = spark.read \
#     .option("header", "true") \
#     .option("inferSchema", "true") \
#     .csv(path)

# print("Spark Version:", spark.version)

# print("\nSchema:")
# df.printSchema()

# print("\nFirst 10 Records:")
# df.show(10, truncate=False)

# print("\nTotal Records:", df.count())

# spark.stop()


# temporary view for SQL queries

# from pyspark.sql import SparkSession

# spark = SparkSession.builder \
#     .appName("SmartCityX-SparkSQL") \
#     .master("local[*]") \
#     .getOrCreate()

# path = "C:/Users/Lenovo/OneDrive/Desktop/SmartCityX/data/traffic.csv"

# df = spark.read \
#     .option("header", "true") \
#     .option("inferSchema", "true") \
#     .csv(path)

# df.createOrReplaceTempView("traffic")

# result = spark.sql("""
# SELECT
#     date_time,
#     weather_main,
#     weather_description,
#     traffic_volume
# FROM traffic
# LIMIT 10
# """)

# print("First 10 Traffic Records Using Spark SQL:")

# result.show(10, truncate=False)

# spark.stop()



# Where condition example using Spark SQL


# from pyspark.sql import SparkSession

# spark = SparkSession.builder \
#     .appName("SmartCityX-SparkSQL-Where") \
#     .master("local[*]") \
#     .getOrCreate()

# path = "C:/Users/Lenovo/OneDrive/Desktop/SmartCityX/data/traffic.csv"

# df = spark.read \
#     .option("header", "true") \
#     .option("inferSchema", "true") \
#     .csv(path)

# df.createOrReplaceTempView("traffic")

# result = spark.sql("""
# SELECT
#     date_time,
#     weather_main,
#     weather_description,
#     traffic_volume
# FROM traffic
# WHERE traffic_volume > 5000
# ORDER BY traffic_volume DESC
# LIMIT 10
# """)

# print("Top 10 Traffic Records With Volume Greater Than 5000:")

# result.show(10, truncate=False)

# spark.stop()


# GROUPBY + AVG

from pyspark.sql import SparkSession

spark = SparkSession.builder \
    .appName("SmartCityX-SparkSQL-GroupBy") \
    .master("local[*]") \
    .getOrCreate()

path = "C:/Users/Lenovo/OneDrive/Desktop/SmartCityX/data/traffic.csv"

df = spark.read \
    .option("header", "true") \
    .option("inferSchema", "true") \
    .csv(path)

df.createOrReplaceTempView("traffic")

result = spark.sql("""
SELECT
    weather_main,
    COUNT(*) AS records,
    ROUND(AVG(traffic_volume), 2) AS average_traffic
FROM traffic
GROUP BY weather_main
ORDER BY average_traffic DESC
""")

print("Average Traffic Volume By Weather:")

result.show(truncate=False)

spark.stop()