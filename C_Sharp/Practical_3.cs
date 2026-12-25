
using System;

// Parent Interface
interface IParent
{
    string name { get; set; }
    int age { get; set; }

    void ParentDetails();
}

// Child Class
class Child : IParent
{
    public string name { get; set; } = "Rakesh";
    public int age { get; set; } = 20;

    public string course = "BSc IT";
    public int semester = 6;

    public void ParentDetails()
    {
        Console.WriteLine("Name: " + name);
        Console.WriteLine("Age: " + age);
    }

    public void ChildDetails()
    {
        Console.WriteLine("Course: " + course);
        Console.WriteLine("Semester: " + semester);
    }
}

// Main Class
class Program
{
    static void Main()
    {
        Child obj = new Child();

        obj.ParentDetails();
        obj.ChildDetails();
    }
}
