from pyspark.sql import SparkSession
from pyspark.sql.functions import col, hour, dayofweek, to_timestamp
from pyspark.ml.feature import VectorAssembler, StandardScaler
from pyspark.ml.clustering import KMeans

spark = SparkSession.builder \
    .appName("SmartCityX-MLlib-KMeans") \
    .master("local[*]") \
    .getOrCreate()

path = "C:/Users/Lenovo/OneDrive/Desktop/SmartCityX/data/traffic.csv"

df = spark.read.csv(
    path,
    header=True,
    inferSchema=True
)

df = df.withColumn(
    "date_time",
    to_timestamp(col("date_time"), "yyyy-MM-dd HH:mm:ss")
)

df = df.withColumn("hour", hour(col("date_time")))
df = df.withColumn("day_of_week", dayofweek(col("date_time")))

df = df.select(
    "temp",
    "rain_1h",
    "snow_1h",
    "clouds_all",
    "hour",
    "day_of_week",
    "traffic_volume"
).dropna()

print("Total Clean Records:", df.count())

features = [
    "temp",
    "rain_1h",
    "snow_1h",
    "clouds_all",
    "hour",
    "day_of_week",
    "traffic_volume"
]

assembler = VectorAssembler(
    inputCols=features,
    outputCol="raw_features"
)

data = assembler.transform(df)

scaler = StandardScaler(
    inputCol="raw_features",
    outputCol="features",
    withStd=True,
    withMean=True
)

scaler_model = scaler.fit(data)

scaled_data = scaler_model.transform(data)

kmeans = KMeans(
    k=3,
    seed=42,
    featuresCol="features",
    predictionCol="cluster"
)

model = kmeans.fit(scaled_data)

predictions = model.transform(scaled_data)

print("\nClustered Traffic Data:")

predictions.select(
    "traffic_volume",
    "hour",
    "day_of_week",
    "cluster"
).show(20)

print("\nCluster Centers:")

for center in model.clusterCenters():
    print(center)

print("\nCluster Sizes:")

predictions.groupBy("cluster") \
    .count() \
    .orderBy("cluster") \
    .show()

print("\nWithin Set Sum of Squared Errors:")
print(model.summary.trainingCost)

spark.stop()