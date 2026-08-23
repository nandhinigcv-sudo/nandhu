import java.util.Scanner;
class loan
{
    public static void main(String args[])
    {
        Scanner scan=new Scanner(System.in);
        int salary = scan.nextInt();
        int age = scan.nextInt();
        if(salary>=20000 || age <=25)
        {
            System.out.print("eligible for loan");
            int  amount = scan.nextInt();
            if(amount<50000)
            {
                System.out.print("eligible for loan amount");
            }
            else{
                System.out.print("maximum loan amount 50000");
            }
        }
        else{
            System.out.print("not eligible for loan");
        }
    }
}