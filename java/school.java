import java.util.Scanner;
public class school
{
    String
     passorfail(int score)
    {
        if(score<35)
        {
            return"fails";
        }
        else{
            return "pass";
        }
    }
    public static void main(String[] args)
    {
        Scanner sc = new Scanner(System.in);
        int total =sc.nextInt();
        school obj1 = new school();
        String result=obj1.passorfail(total);
        System.out.println(result);
    }
}