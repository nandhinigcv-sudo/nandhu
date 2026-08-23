import java.util.Scanner;
class size
{
    public static void main(String args[])
    {
        Scanner scan= new Scanner(System.in);
        
        int sizes=scan.nextInt();
        int[] mark = new int[sizes];
        for(int i=0;i<=sizes-1;i=i+1)
        {
            mark[i]=scan.nextInt();
            //System.out.println(i);
            
        }

       
        int middleIndex=sizes/2;
        System.out.println(mark[middleIndex]);
    

    }
}