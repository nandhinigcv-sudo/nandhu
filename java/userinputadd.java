import java.util.Scanner;
class userinputadd
{
    public static void main(String args[])
    {
        Scanner sc=new Scanner(System.in);
        System.out.println("enter the a number:");
        int a=sc.nextInt();
        System.out.println("enter the b number");
        int b=sc.nextInt();
        System.out.println("add two numbers:" + (a+b));

    }
}