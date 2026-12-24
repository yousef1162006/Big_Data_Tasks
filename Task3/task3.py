from pyspark.sql import SparkSession
from pyspark.sql.functions import avg, col


spark = SparkSession.builder \
    .appName("Student Data Analysis") \
    .getOrCreate()


data = [
    (1, "Yousef Tarek", "Computer Science", 92),
    (2, "Ahmed Sarhan", "Computer Science", 85),
    (3, "Mohamed Hytham", "Information Systems", 78),
    (4, "Omar Ali", "Data Science", 88),
    (5, "Mona Hassan", "Computer Science", 74),
    (6, "Sara Mahmoud", "Data Science", 95),
]
columns = ["ID", "Name", "Department", "Grade"]

df = spark.createDataFrame(data, columns)


print("\n=== All Student Records ===")
df.show()


print("\n=== DataFrame Schema ===")
df.printSchema()


print("\n=== Students with Grade >= 80 ===")
filtered_df = df.filter(col("Grade") >= 80)
filtered_df.show()


total_students = df.count()
print(f"\n=== Total Number of Students: {total_students} ===")


avg_grade = df.select(avg("Grade").alias("Average_Grade"))
print("\n=== Average Grade ===")
avg_grade.show()


print("\n=== Names and Grades Only ===")
df.select("Name", "Grade").show()


filtered_df.coalesce(1).write.mode("overwrite").option("header", "true").csv("filtered_students_csv")
print("\n=== Filtered results saved to 'filtered_students_csv' folder ===")


spark.stop()