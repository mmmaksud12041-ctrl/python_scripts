public class Student
{
    private int rollno;
    private String name;
    private float fee;
    public Student(int rollno, String name, float fee)
    {
        this.rollno=rollno;
        this.name=name;
        this.fee=fee;
    }
    public void display()
    {
        System.out.println(rollno+" "+name+" "+fee);
    }
    public static void main(String args[])
    {
        Student s1 = new Student(111,"Ankit",5000);
        s1.display();
    }
}
