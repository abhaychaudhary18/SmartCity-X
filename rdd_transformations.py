# from pyspark.sql import SparkSession

# spark = SparkSession.builder \
#     .appName("SmartCityX-RDD-Transformations") \
#     .master("local[*]") \
#     .getOrCreate()

# sc = spark.sparkContext

# path = "C:/Users/Lenovo/OneDrive/Desktop/SmartCityX/data/traffic.csv"

# rdd = sc.textFile(path)

# header = rdd.first()

# data = rdd.zipWithIndex() \
#     .filter(lambda x: x[1] > 0) \
#     .map(lambda x: x[0])

# traffic_volume = data.map(lambda x: int(x.split(",")[-1]))

# print("First 10 Traffic Volume Values:")

# for value in traffic_volume.take(10):
#     print(value)

# spark.stop()


# filtered_traffic = traffic_volume.filter(lambda x: x > 5000)

# from pyspark.sql import SparkSession

# spark = SparkSession.builder \
#     .appName("SmartCityX-RDD-Filter") \
#     .master("local[*]") \
#     .getOrCreate()

# sc = spark.sparkContext

# path = "C:/Users/Lenovo/OneDrive/Desktop/SmartCityX/data/traffic.csv"

# rdd = sc.textFile(path)

# data = rdd.zipWithIndex() \
#     .filter(lambda x: x[1] > 0) \
#     .map(lambda x: x[0])

# traffic_volume = data.map(lambda x: int(x.split(",")[-1]))

# high_traffic = traffic_volume.filter(lambda x: x > 5000)

# print("Traffic Volume Greater Than 5000:")

# for value in high_traffic.take(10):
#     print(value)

# spark.stop()


# flat_mapped_traffic = data.flatMap(lambda x: x.split(","))

# from pyspark.sql import SparkSession

# spark = SparkSession.builder \
#     .appName("SmartCityX-RDD-flatMap") \
#     .master("local[*]") \
#     .getOrCreate()

# sc = spark.sparkContext

# path = "C:/Users/Lenovo/OneDrive/Desktop/SmartCityX/data/traffic.csv"

# rdd = sc.textFile(path)

# data = rdd.zipWithIndex() \
#     .filter(lambda x: x[1] > 0) \
#     .map(lambda x: x[0])

# weather = data.map(lambda x: x.split(",")[6])

# words = weather.flatMap(lambda x: x.split(" "))

# print("Weather Description Words:")

# for word in words.take(20):
#     print(word)

# spark.stop()


# reduced_traffic = traffic_volume.reduce(lambda x, y: x + y)


# from pyspark.sql import SparkSession

# spark = SparkSession.builder \
#     .appName("SmartCityX-RDD-ReduceByKey") \
#     .master("local[*]") \
#     .getOrCreate()

# sc = spark.sparkContext

# path = "C:/Users/Lenovo/OneDrive/Desktop/SmartCityX/data/traffic.csv"

# rdd = sc.textFile(path)

# data = rdd.zipWithIndex() \
#     .filter(lambda x: x[1] > 0) \
#     .map(lambda x: x[0])

# weather = data.map(lambda x: x.split(",")[6])

# weather_count = weather.map(lambda x: (x, 1)) \
#     .reduceByKey(lambda a, b: a + b)

# print("Weather Description Frequency:")

# for item in weather_count.collect():
#     print(item)

# spark.stop()


# sorted_weather_count = weather_count.sortBy(lambda x: x[1], ascending=False)

# from pyspark.sql import SparkSession

# spark = SparkSession.builder \
#     .appName("SmartCityX-RDD-SortByKey") \
#     .master("local[*]") \
#     .getOrCreate()

# sc = spark.sparkContext

# path = "C:/Users/Lenovo/OneDrive/Desktop/SmartCityX/data/traffic.csv"

# rdd = sc.textFile(path)

# data = rdd.zipWithIndex() \
#     .filter(lambda x: x[1] > 0) \
#     .map(lambda x: x[0])

# weather = data.map(lambda x: x.split(",")[6])

# weather_count = weather.map(lambda x: (x, 1)) \
#     .reduceByKey(lambda a, b: a + b)

# sorted_weather = weather_count.map(lambda x: (x[1], x[0])) \
#     .sortByKey(ascending=False)

# print("Weather Description Sorted By Frequency:")

# for item in sorted_weather.collect():
#     print(item)

# spark.stop()


# distinct_weather = weather.distinct()

# from pyspark.sql import SparkSession

# spark = SparkSession.builder \
#     .appName("SmartCityX-RDD-Distinct") \
#     .master("local[*]") \
#     .getOrCreate()

# sc = spark.sparkContext

# path = "C:/Users/Lenovo/OneDrive/Desktop/SmartCityX/data/traffic.csv"

# rdd = sc.textFile(path)

# data = rdd.zipWithIndex() \
#     .filter(lambda x: x[1] > 0) \
#     .map(lambda x: x[0])

# weather = data.map(lambda x: x.split(",")[6])

# unique_weather = weather.distinct()

# print("Unique Weather Descriptions:")

# for item in unique_weather.collect():
#     print(item)

# print("\nTotal Unique Weather Descriptions:", unique_weather.count())

# spark.stop()


# grouped_traffic = data.map(lambda x: (x.split(",")[6], int(x.split(",")[-1]))) \

from pyspark.sql import SparkSession

spark = SparkSession.builder \
    .appName("SmartCityX-RDD-GroupByKey") \
    .master("local[*]") \
    .getOrCreate()

sc = spark.sparkContext

path = "C:/Users/Lenovo/OneDrive/Desktop/SmartCityX/data/traffic.csv"

rdd = sc.textFile(path)

data = rdd.zipWithIndex() \
    .filter(lambda x: x[1] > 0) \
    .map(lambda x: x[0])

weather_traffic = data.map(
    lambda x: (x.split(",")[6], int(x.split(",")[-1]))
)

grouped = weather_traffic.groupByKey()

print("Weather Category and Traffic Volumes:")

for weather, values in grouped.take(10):
    print(weather, list(values)[:5])

spark.stop()