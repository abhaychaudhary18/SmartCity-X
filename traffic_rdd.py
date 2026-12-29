from pyspark.sql import SparkSession

spark = SparkSession.builder \
    .appName("SmartCityX-RDD") \
    .master("local[*]") \
    .getOrCreate()

sc = spark.sparkContext

path = "C:/Users/Lenovo/OneDrive/Desktop/SmartCityX/data/traffic.csv"

rdd = sc.textFile(path)

print("Spark Version:", spark.version)

print("\nTotal Lines:", rdd.count())

header = rdd.first()

print("\nHeader:")
print(header)

print("\nFirst 5 Records:")
for row in rdd.take(5):
    print(row)

data = rdd.zipWithIndex() \
    .filter(lambda x: x[1] > 0) \
    .map(lambda x: x[0])

print("\nData Records:", data.count())

spark.stop()