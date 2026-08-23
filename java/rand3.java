import java.util.Random;
class rand3
{
    public static void main(String args[])
    {
        Random rand = new Random();
        int newstring = rand.nextInt();
        while(newstring!=90)
        {
            newstring=rand.nextInt(99);
            System.out.println(newstring);
        }
    }
}