from pyspark.sql import SparkSession
from pyspark.sql.functions import avg, col

# 1. Create a Spark Session
spark = SparkSession.builder \
    .appName("Student Data Analysis") \
    .getOrCreate()

# 2. Create a DataFrame containing student data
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

# 3. Display all records
print("\n=== All Student Records ===")
df.show()

# 4. Display the DataFrame schema
print("\n=== DataFrame Schema ===")
df.printSchema()

# 5. Filter students who have grades >= 80
print("\n=== Students with Grade >= 80 ===")
filtered_df = df.filter(col("Grade") >= 80)
filtered_df.show()

# 6. Count the total number of students
total_students = df.count()
print(f"\n=== Total Number of Students: {total_students} ===")

# 7. Calculate the average grade
avg_grade = df.select(avg("Grade").alias("Average_Grade"))
print("\n=== Average Grade ===")
avg_grade.show()

# 8. Display students' names and grades only
print("\n=== Names and Grades Only ===")
df.select("Name", "Grade").show()

# 9. Save the filtered results into a CSV file
filtered_df.coalesce(1).write.mode("overwrite").option("header", "true").csv("filtered_students_csv")
print("\n=== Filtered results saved to 'filtered_students_csv' folder ===")

# Stop Spark Session
spark.stop()