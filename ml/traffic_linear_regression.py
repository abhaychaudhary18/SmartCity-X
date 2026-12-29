from pyspark.sql import SparkSession
from pyspark.sql.functions import col, hour, dayofweek, to_timestamp
from pyspark.ml.feature import VectorAssembler
from pyspark.ml.regression import LinearRegression
from pyspark.ml.evaluation import RegressionEvaluator

spark = SparkSession.builder \
    .appName("SmartCityX-MLlib-LinearRegression") \
    .master("local[*]") \
    .getOrCreate()

path = "C:/Users/Lenovo/OneDrive/Desktop/SmartCityX/data/traffic.csv"

df = spark.read.csv(path, header=True, inferSchema=True)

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

print("\nSample Data:")
df.show(10, truncate=False)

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
    col("traffic_volume").alias("label")
)

train_data, test_data = data.randomSplit(
    [0.8, 0.2],
    seed=42
)

print("Training Records:", train_data.count())
print("Testing Records:", test_data.count())

lr = LinearRegression(
    featuresCol="features",
    labelCol="label"
)

model = lr.fit(train_data)

predictions = model.transform(test_data)

print("\nPredictions:")
predictions.select(
    "label",
    "prediction"
).show(10)

rmse_evaluator = RegressionEvaluator(
    labelCol="label",
    predictionCol="prediction",
    metricName="rmse"
)

mae_evaluator = RegressionEvaluator(
    labelCol="label",
    predictionCol="prediction",
    metricName="mae"
)

r2_evaluator = RegressionEvaluator(
    labelCol="label",
    predictionCol="prediction",
    metricName="r2"
)

rmse = rmse_evaluator.evaluate(predictions)
mae = mae_evaluator.evaluate(predictions)
r2 = r2_evaluator.evaluate(predictions)

print("\n===== MODEL EVALUATION =====")
print("RMSE:", rmse)
print("MAE:", mae)
print("R2:", r2)

print("\nCoefficients:", model.coefficients)
print("Intercept:", model.intercept)

spark.stop()