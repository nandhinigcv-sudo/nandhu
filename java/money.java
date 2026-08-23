import java.util.Scanner;
class money{
    public static void main(String args[])
    {
        int[] mark = new int[11];
        Scanner scan=new Scanner(System.in);
        for (int i=0;i<=10;i=i+1)
        {
            mark[i]=scan.nextInt();
        }
        for(int i=0;i<=10;i=i+1)
        {
            System.out.print(mark[i]);
        }
    }
}