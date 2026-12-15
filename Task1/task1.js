const mongoose = require("mongoose");

//Connect to MongoDB
mongoose
.connect("mongodb+srv://tarqy0977_db_user:<db_password>@cluster0.3g8ofi7.mongodb.net/universityDB")
  .then(() => {
    console.log("MongoDB Connected Successfully");
    runOperations();
  })
  .catch((error) => {
    console.log("Database Connection Error:", error);
  });

//Schema
const studentSchema = new mongoose.Schema({
  id: Number,
  student: String,
  age: Number,
});

const student = mongoose.model("student", studentSchema);


async function runOperations() {
  try {
    //POST
    const postStudents = await student.create([
      { id: 1, student: "Yousef Tarek", age: 20 },
      { id: 2, student: "Omar Mohamed", age: 21 },
    ]);
    console.log("\n1. POST (Created):", postStudents);

    //GET
    const getStudents = await student.find();
    console.log("\n2. GET (All Students):", getStudents);

    //PATCH
    const patchStudent = await student.findOneAndUpdate(
      { id: 1 },
      { age: 22 },
      { new: true }
    );
    console.log("\n3. PATCH (Updated Student id=1):", patchStudent);

    //DELETE
    const deleteStudent = await student.findOneAndDelete({ id: 2 });
    console.log("\n4. DELETE (Deleted Student id=2):", deleteStudent);
  } catch (error) {
    console.log("Database Error:", error);
  } finally {
    await mongoose.connection.close();
    console.log("\nConnection Closed.");
  }
}