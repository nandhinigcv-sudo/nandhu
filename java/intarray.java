import java.util.Scanner;
class intarray{
    public static void main(String args[])
    {
        int[] marks = new int[5];
        Scanner sc = new Scanner(System.in);
        marks[0]=sc.nextInt();
        marks[1]=sc.nextInt();
        marks[2]=sc.nextInt();
        marks[3]=sc.nextInt();
        int total= marks[0]+ marks[1]+ marks[2]+ marks[3];
        System.out.print(total);
    }
}