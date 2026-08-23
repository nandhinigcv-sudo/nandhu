import java.util.Scanner;
class dowhile
{
    public static void main(String args[])
    {
        Scanner scan = new Scanner(System.in);
        int count=1;
        do {
            System.out.println("john");
            count=scan.nextInt();
        }while(count<10);
    }
}