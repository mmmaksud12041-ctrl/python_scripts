//reversing the number in given in CLI argument

import java.io.*;
public class SetA2 {
    public static void main(String[] args) throws IOException {
        int num;
        int reverse = 0;
        num = Integer.parseInt(args[0]);
        while(num != 0){
            int digit = num % 10;
            reverse = reverse * 10 + digit;
            num = num / 10;
        }
        System.out.println("Reversed number: "+reverse);
    }
}
