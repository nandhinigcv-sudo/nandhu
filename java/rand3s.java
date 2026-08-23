import java.util.Scanner;
class rand3s{
    public static void main(String args[])
    {
        Scanner sc = new Scanner(System.in);
        String nandhu=sc.nextLine();
        while(!nandhu.equals("papa"))
        {
            
            System.out.println(nandhu);
            nandhu=sc.nextLine();
        }
    }
}