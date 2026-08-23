import java.util.Random;
class rand1wh
{
    public static void main(String args[])
    {
        Random rand=new Random();
        int newnum=0;
        while(newnum!=5)
        {
            newnum=rand.nextInt(51);
            System.out.println(newnum);
        }
    }
}