from pyspark.sql import SparkSession
from pyspark.sql.functions import col, hour, dayofweek, to_timestamp
from pyspark.ml.feature import VectorAssembler
from pyspark.ml.classification import NaiveBayes
from pyspark.ml.evaluation import MulticlassClassificationEvaluator

spark = SparkSession.builder \
    .appName("SmartCityX-MLlib-NaiveBayes") \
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

median_traffic = df.approxQuantile(
    "traffic_volume",
    [0.5],
    0.01
)[0]

print("Median Traffic Volume:", median_traffic)

df = df.withColumn(
    "label",
    (col("traffic_volume") >= median_traffic).cast("double")
)

features = [
    "temp",
    "rain_1h",
    "snow_1h",
    "clouds_all",
    "hour",
    "day_of_week"
]

assembler = VectorAssembler(
    inputCols=features,
    outputCol="features"
)

data = assembler.transform(df).select(
    "features",
    "label"
)

train_data, test_data = data.randomSplit(
    [0.8, 0.2],
    seed=42
)

print("Training Records:", train_data.count())
print("Testing Records:", test_data.count())

nb = NaiveBayes(
    featuresCol="features",
    labelCol="label",
    modelType="gaussian"
)

model = nb.fit(train_data)

predictions = model.transform(test_data)

accuracy_evaluator = MulticlassClassificationEvaluator(
    labelCol="label",
    predictionCol="prediction",
    metricName="accuracy"
)

f1_evaluator = MulticlassClassificationEvaluator(
    labelCol="label",
    predictionCol="prediction",
    metricName="f1"
)

accuracy = accuracy_evaluator.evaluate(predictions)
f1 = f1_evaluator.evaluate(predictions)

print("\n===== NAIVE BAYES MODEL EVALUATION =====")
print("Accuracy:", accuracy)
print("F1 Score:", f1)

print("\nPi:")
print(model.pi)

print("\nTheta:")
print(model.theta)

print("\nConfusion Matrix:")
predictions.groupBy(
    "label",
    "prediction"
).count().orderBy(
    "label",
    "prediction"
).show()

spark.stop()