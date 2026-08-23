public class fp
{
    int a=2;
    int b=3;
    
    void add()
    {
        System.out.println(a+b);
    }
    void sub()
    {
        System.out.println(a-b);
    }
    void mul()
    {
        System.out.println(a*b);
    }

    
    public static void main(String args[])
    {
        fp obj = new fp();
        obj.add();
        obj.sub();
        obj.mul();
    }
}