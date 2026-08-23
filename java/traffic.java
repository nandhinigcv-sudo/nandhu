import java.util.Scanner;
class traffic
{
    public static void main(String args[])
    {
        Scanner scan=new Scanner(System.in);
        String singnal= scan.nextLine();
        if(singnal.equals("red"))
        {
            System.out.print("stop");
        }
        else if(singnal.equals("green"))
        {
            System.out.print("go");
        }
        else if(singnal.equals("yellow"))
        {
            System.out.print("get ready");
        }
    }
}