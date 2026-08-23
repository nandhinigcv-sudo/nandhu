public class fp1{
    void powder(int amount)
    {
        System.out.println(amount);
        System.out.println("get powder");
    }
    void chocolate(int rate)
    {
        System.out.println(rate);
        System.out.println("take chocolate");
    }
    public static void main(String args[])
    {
        fp1 obj1 = new fp1();
        obj1.powder(34);
        obj1.chocolate(90);
    }
}