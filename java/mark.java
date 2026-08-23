import java.util.Scanner;
class mark
{
    public static void main(String args[])
    {
        Scanner scan = new Scanner(System.in);
        int mark1 = scan.nextInt();
        int mark2 = scan.nextInt();
        int mark3 = scan.nextInt();
        int mark4 = scan.nextInt();
        int mark5 = scan.nextInt();
        int average = mark1+mark2+mark3+mark4+mark5/5;
        if(average<35)
        {
            System.out.print("addtional class");

        }
        else{
            System.out.print("good");
        }
    }
}