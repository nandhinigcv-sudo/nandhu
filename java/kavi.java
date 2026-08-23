import java.util.Random;
class kavi
{
    public static void main(String args[])
    {
        Random rand=new Random();
        int newnum=0;
        while(newnum!=5)
        {
            newnum=rand.nextInt(11);
            System.out.println(newnum);
        }
    }
}