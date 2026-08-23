package emc_java_turtorial;
public class cons
{
    int marks;
    String name;
    student(int a,String b)
    {
        int marks=a;
        String name=b;
        

    }
    public static void main(String[] args)
    {
        student mn = new student(48,"something");
        System.out.println(mn.marks);
        
    }
}