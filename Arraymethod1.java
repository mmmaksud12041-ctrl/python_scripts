//array sum using for loop

import java.util.Arrays;
public class SetA3 {
    public static void main(String[] args){
        int[] num = {2,4,5,7,8,6,1};
        int sum = 0;

        for (int i = 0;i < num.length;i++){
            sum += num[i];
        }

        Arrays.sort(num);

        System.out.println("Sum of Array: "+sum);
        System.out.println("Sorted Array: "+Arrays.toString(num));

        
    }
}
