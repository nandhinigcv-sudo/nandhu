import java.util.Scanner;
class userwin{
    public static void main(String args[])
    {
        Scanner sc= new Scanner(System.in);
        String rcb = sc.nextLine();
        if(rcb.equals("win"))
        {
            System.out.print("cup it`s me");
        }
        else{
            System.out.print("no cup");
        }
    }
}