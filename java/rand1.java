import java.util.Random;
class rand1
{
    public static void main(String args[])
    {
        Random rand=new Random();
        int newnum=rand.nextInt(13);
        System.out.print(newnum);
    }
}